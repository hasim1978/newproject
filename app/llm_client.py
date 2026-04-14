from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Any

from openai import OpenAI


@dataclass
class LLMResponse:
    content: str
    model: str


class LLMClient:
    """Small wrapper around OpenAI chat completions with a mock fallback."""

    def __init__(self) -> None:
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.use_mock = os.getenv("MOCK_LLM", "false").lower() == "true"
        self.client: OpenAI | None = None
        if self.api_key and not self.use_mock:
            self.client = OpenAI(api_key=self.api_key)

    def _extract_text(self, user_prompt: str) -> str:
        markers = [
            "Input:\n",
            "Text:\n",
            "Source text:\n",
            'Text to analyze: "',
        ]
        for marker in markers:
            if marker in user_prompt:
                text = user_prompt.split(marker, maxsplit=1)[-1]
                if marker == 'Text to analyze: "' and text.endswith('"'):
                    return text[:-1]
                return text
        return user_prompt

    def _mock_summarize(self, user_prompt: str, max_length: int) -> str:
        text = self._extract_text(user_prompt)
        words = text.split()
        return " ".join(words[:max_length]).strip() or "No content."

    def _mock_sentiment(self, user_prompt: str) -> str:
        text = self._extract_text(user_prompt).lower()
        positive_tokens = {"love", "great", "excellent", "happy", "smooth", "good"}
        negative_tokens = {"bad", "terrible", "hate", "awful", "crash", "bug"}
        pos_hits = sum(token in text for token in positive_tokens)
        neg_hits = sum(token in text for token in negative_tokens)
        if pos_hits > neg_hits:
            sentiment = "positive"
            confidence = 0.79
            explanation = "More positive expressions than negative ones."
        elif neg_hits > pos_hits:
            sentiment = "negative"
            confidence = 0.78
            explanation = "More negative expressions than positive ones."
        else:
            sentiment = "neutral"
            confidence = 0.55
            explanation = "Balanced or unclear sentiment cues."
        return json.dumps(
            {
                "sentiment": sentiment,
                "confidence": confidence,
                "explanation": explanation,
            }
        )

    def chat(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.2,
        response_format: dict[str, str] | None = None,
    ) -> LLMResponse:
        if self.use_mock or self.client is None:
            if "summary" in user_prompt.lower() or "summarize" in user_prompt.lower():
                max_words = 120
                for token in user_prompt.split():
                    if token.isdigit():
                        max_words = int(token)
                        break
                return LLMResponse(
                    content=self._mock_summarize(user_prompt, max_words),
                    model="mock-llm",
                )
            return LLMResponse(content=self._mock_sentiment(user_prompt), model="mock-llm")

        kwargs: dict[str, Any] = {}
        if response_format:
            kwargs["response_format"] = response_format

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=temperature,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            **kwargs,
        )
        content = response.choices[0].message.content or ""
        return LLMResponse(content=content, model=self.model)
