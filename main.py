from __future__ import annotations

import json
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from pydantic import ValidationError

from app.llm_client import LLMClient
from app.models import (
    HealthResponse,
    SentimentRequest,
    SentimentResponse,
    SummarizeRequest,
    SummarizeResponse,
)
from app.prompts import sentiment_prompt, summarize_prompt

app = FastAPI(title="LLM Prompt Experiments API", version="1.0.0")
llm_client = LLMClient()


def _truncate_to_words(text: str, max_words: int) -> str:
    words = text.split()
    if len(words) <= max_words:
        return text.strip()
    return " ".join(words[:max_words]).strip()


def _parse_json_response(raw: str) -> dict:
    candidate = raw.strip()
    if candidate.startswith("```"):
        lines = candidate.splitlines()
        if len(lines) >= 3:
            candidate = "\n".join(lines[1:-1]).strip()
    return json.loads(candidate)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", timestamp=datetime.now(timezone.utc))


@app.post("/summarize", response_model=SummarizeResponse)
def summarize(payload: SummarizeRequest) -> SummarizeResponse:
    system_prompt, user_prompt = summarize_prompt(
        payload.prompt_variant, payload.text, payload.max_length
    )
    llm_response = llm_client.chat(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        temperature=0.2,
    )
    return SummarizeResponse(
        summary=_truncate_to_words(llm_response.content, payload.max_length),
        prompt_variant=payload.prompt_variant,
        model=llm_response.model,
    )


@app.post("/analyze-sentiment", response_model=SentimentResponse)
def analyze_sentiment(payload: SentimentRequest) -> SentimentResponse:
    system_prompt, user_prompt = sentiment_prompt(payload.prompt_variant, payload.text)
    llm_response = llm_client.chat(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        temperature=0.0,
        response_format={"type": "json_object"},
    )
    try:
        parsed = _parse_json_response(llm_response.content)
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=502, detail="Invalid JSON from model") from exc

    try:
        return SentimentResponse(
            sentiment=parsed["sentiment"],
            confidence=float(parsed["confidence"]),
            explanation=parsed["explanation"],
            prompt_variant=payload.prompt_variant,
            model=llm_response.model,
        )
    except (KeyError, TypeError, ValueError, ValidationError) as exc:
        raise HTTPException(
            status_code=502, detail="Model output missing required sentiment fields"
        ) from exc
