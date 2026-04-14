# FastAPI + Render Submission (Template)

> Copy this into Google Docs or Notion and replace placeholders.

## 1) Links

- **Render URL (public):** `https://<your-render-service>.onrender.com`
- **GitHub Repo URL:** `https://github.com/<your-user>/<your-repo>`

---

## 2) Endpoint Verification + Screenshots

Include screenshots of request + response for all 3 endpoints (Postman, Hoppscotch, curl in terminal, or FastAPI docs UI).

### A. GET `/health`

Example:

```bash
curl https://<your-render-service>.onrender.com/health
```

Expected response:

```json
{
  "status": "ok",
  "timestamp": "2026-04-14T12:00:00.000000+00:00"
}
```

> Add screenshot here.

### B. POST `/summarize`

Example:

```bash
curl -X POST https://<your-render-service>.onrender.com/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "FastAPI is a modern framework for APIs...",
    "max_length": 60,
    "prompt_variant": "v3"
  }'
```

Expected response shape:

```json
{
  "summary": "...",
  "prompt_variant": "v3",
  "model": "gpt-4o-mini"
}
```

> Add screenshot here.

### C. POST `/analyze-sentiment`

Example:

```bash
curl -X POST https://<your-render-service>.onrender.com/analyze-sentiment \
  -H "Content-Type: application/json" \
  -d '{
    "text": "I love how smooth the onboarding is.",
    "prompt_variant": "v3"
  }'
```

Expected response shape:

```json
{
  "sentiment": "positive",
  "confidence": 0.91,
  "explanation": "...",
  "prompt_variant": "v3",
  "model": "gpt-4o-mini"
}
```

> Add screenshot here.

---

## 3) Prompt Engineering Experiments

### A. `/summarize` Prompt Variations

#### Variant v1 (Basic instruction)

Prompt idea:
- direct one-line summarization request + max word limit

Example output:
- concise but occasionally drops nuance.

#### Variant v2 (Structured instruction)

Prompt idea:
- numbered constraints (keep key claims, remove filler, plain language)

Example output:
- clearer and more complete than v1, but sometimes slightly verbose.

#### Variant v3 (Constraint-heavy + quality guardrails) **[Best]**

Prompt idea:
- explicit formatting, factuality constraints, anti-speculation, neutral tone

Example output:
- most reliable balance of brevity + completeness.

Why v3 worked best:
- Adding explicit quality criteria reduced hallucinations and kept outputs within length constraints more consistently.
- The “preserve core facts, actors, outcomes” instruction improved faithfulness.

---

### B. `/analyze-sentiment` Prompt Variations

#### Variant v1 (Simple JSON request)

Prompt idea:
- ask for JSON with sentiment, confidence, explanation.

Example output:
- usually correct sentiment, but JSON formatting can drift.

#### Variant v2 (Schema-first strict JSON)

Prompt idea:
- provide exact JSON schema and constraints.

Example output:
- better JSON consistency and confidence calibration.

#### Variant v3 (Few-shot hints + strict output) **[Best]**

Prompt idea:
- strict JSON + short instructions + mini examples for each class.

Example output:
- highest label consistency and better explanation quality for edge cases.

Why v3 worked best:
- Few-shot examples reduced ambiguity between neutral and mixed sentiment.
- Explicit “JSON only” and one-sentence explanation improved parseability and clarity.

---

## 4) What I Learned from PromptingGuide.ai (2-3 paragraphs)

Reading the Prompting Guide clarified that prompt quality depends on specificity and structure more than verbosity. In basic prompting, I got much better outputs by defining role, task, and constraints clearly (for example, max length and “no speculation” for summaries). I also learned that output formatting instructions are essential when building API endpoints that parse model responses. Asking for strict JSON and naming required keys significantly reduced malformed outputs.

Few-shot prompting had a strong practical effect on sentiment analysis. Adding short examples for positive, negative, and neutral labels improved classification consistency, especially for borderline text. The examples gave the model a clearer decision boundary than natural-language instructions alone. This made confidence scores feel more calibrated and explanations more grounded in specific wording.

From chain-of-thought material, the most useful takeaway for production APIs was *not* to request long hidden reasoning, but to use decomposition prompts that ask the model to follow a sequence of checks internally (label, confidence, explanation) and return only the final structured result. This improved reliability while keeping responses concise and parseable. Overall, the guide reinforced that well-scoped prompts, clear schemas, and targeted examples produce higher-quality outputs than vague instructions.
