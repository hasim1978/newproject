from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    timestamp: datetime


class SummarizeRequest(BaseModel):
    text: str = Field(min_length=1, description="Input text to summarize.")
    max_length: int = Field(
        ge=20,
        le=500,
        description="Approximate maximum number of words for the summary.",
    )
    prompt_variant: Literal["v1", "v2", "v3"] = Field(
        default="v3",
        description="Prompt variation identifier to use for summarization.",
    )


class SummarizeResponse(BaseModel):
    summary: str
    prompt_variant: str
    model: str


class SentimentRequest(BaseModel):
    text: str = Field(min_length=1, description="Input text to analyze.")
    prompt_variant: Literal["v1", "v2", "v3"] = Field(
        default="v3",
        description="Prompt variation identifier to use for sentiment analysis.",
    )


class SentimentResponse(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]
    confidence: float = Field(ge=0, le=1)
    explanation: str
    prompt_variant: str
    model: str
