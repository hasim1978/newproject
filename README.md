# LLM Prompt Experiments API (FastAPI + Render)

This project implements the required API with three endpoints:

- `GET /health` - returns service health and timestamp
- `POST /summarize` - summarizes input text with configurable `max_length`
- `POST /analyze-sentiment` - returns sentiment, confidence, and explanation

It also includes prompt engineering experiments with **3 prompt variants** for each LLM endpoint.

## Tech Stack

- FastAPI
- OpenAI API (with optional mock mode)
- Pytest
- Render (free-tier deployment target)

## Local Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables:

```bash
export OPENAI_API_KEY="<your-openai-key>"
export OPENAI_MODEL="gpt-4o-mini"
export MOCK_LLM="false"
```

If you want to run without an API key for local testing:

```bash
export MOCK_LLM="true"
```

4. Start the server:

```bash
uvicorn main:app --reload
```

5. Open interactive docs:

`http://127.0.0.1:8000/docs`

## Endpoint Specs

### `GET /health`

Response:

```json
{
  "status": "ok",
  "timestamp": "2026-04-14T12:00:00.000000+00:00"
}
```

### `POST /summarize`

Request body:

```json
{
  "text": "Long source text...",
  "max_length": 80,
  "prompt_variant": "v3"
}
```

- `prompt_variant` options: `v1`, `v2`, `v3`

Response body:

```json
{
  "summary": "Generated summary...",
  "prompt_variant": "v3",
  "model": "gpt-4o-mini"
}
```

### `POST /analyze-sentiment`

Request body:

```json
{
  "text": "I love how smooth this is.",
  "prompt_variant": "v3"
}
```

Response body:

```json
{
  "sentiment": "positive",
  "confidence": 0.91,
  "explanation": "Positive sentiment due to words like 'love' and 'smooth'.",
  "prompt_variant": "v3",
  "model": "gpt-4o-mini"
}
```

## Prompt Variant Experiments

Prompt templates are in `app/prompts.py`.

### Summarization

- `v1`: basic concise instruction
- `v2`: structured numbered constraints
- `v3`: strongest guardrails (factuality, neutral tone, compression)

### Sentiment Analysis

- `v1`: simple JSON instruction
- `v2`: strict schema-first JSON
- `v3`: schema + mini few-shot examples

## Testing

Run tests:

```bash
pytest
```

## Deployment (Render)

Detailed instructions: `docs/render-deploy.md`

Render build/start commands:

- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## Submission Doc Template

Use `docs/submission-template.md` to prepare the required Google Doc/Notion submission with:

1. Render URL + GitHub repo link
2. Screenshots of all endpoints
3. Prompt variation experiments and best variant reasoning
4. PromptingGuide.ai learning summary