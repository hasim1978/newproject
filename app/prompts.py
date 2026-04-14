from __future__ import annotations


def summarize_prompt(variant: str, text: str, max_length: int) -> tuple[str, str]:
    """Return system and user prompts for summarization experiments."""
    if variant == "v1":
        system_prompt = (
            "You are a concise assistant. Summarize user text accurately without "
            "adding new facts."
        )
        user_prompt = (
            f"Summarize the following text in no more than {max_length} words.\n\n"
            f"Text:\n{text}"
        )
        return system_prompt, user_prompt

    if variant == "v2":
        system_prompt = (
            "You are an expert editor. Produce highly readable summaries for a "
            "general audience."
        )
        user_prompt = (
            "Task:\n"
            f"1) Write a summary capped at {max_length} words.\n"
            "2) Keep the most important claims.\n"
            "3) Remove repetition and filler.\n"
            "4) Use plain language.\n\n"
            f"Source text:\n{text}"
        )
        return system_prompt, user_prompt

    # v3: strongest default with explicit structure and quality checks.
    system_prompt = (
        "You are a careful summarization system that optimizes for factuality "
        "and compression."
    )
    user_prompt = (
        "Follow these rules:\n"
        f"- Return only one paragraph, at most {max_length} words.\n"
        "- Preserve core facts, actors, and outcomes.\n"
        "- Avoid speculation and avoid copying long phrases.\n"
        "- Maintain neutral tone.\n\n"
        f"Input:\n{text}"
    )
    return system_prompt, user_prompt


def sentiment_prompt(variant: str, text: str) -> tuple[str, str]:
    """Return system and user prompts for sentiment experiments."""
    if variant == "v1":
        system_prompt = "You are a sentiment classifier."
        user_prompt = (
            "Analyze the sentiment of the text and return JSON with keys: "
            'sentiment, confidence, explanation. Sentiment must be one of '
            '"positive", "negative", or "neutral". Confidence must be 0-1.\n\n'
            f"Text:\n{text}"
        )
        return system_prompt, user_prompt

    if variant == "v2":
        system_prompt = (
            "You are a strict JSON API that classifies sentiment and gives a short reason."
        )
        user_prompt = (
            "Classify sentiment and produce exactly this JSON schema:\n"
            '{\n  "sentiment": "positive|negative|neutral",\n'
            '  "confidence": 0.00,\n  "explanation": "short reason"\n}\n\n'
            "Guidance:\n"
            "- Use neutral if mixed/unclear.\n"
            "- Confidence should reflect language certainty.\n\n"
            f"Text:\n{text}"
        )
        return system_prompt, user_prompt

    # v3: includes mini few-shot guidance in instructions.
    system_prompt = (
        "You are an expert sentiment analyst returning strict JSON only."
    )
    user_prompt = (
        "Instructions:\n"
        "1) Decide sentiment: positive, negative, or neutral.\n"
        "2) Give confidence between 0 and 1.\n"
        "3) Explain in one sentence with evidence from wording.\n"
        "4) Output valid JSON only.\n\n"
        "Examples:\n"
        '- "I loved the quick support and smooth onboarding." -> positive\n'
        '- "The app keeps crashing and support is unresponsive." -> negative\n'
        '- "The product is fine but nothing stands out." -> neutral\n\n'
        f'Text to analyze: "{text}"'
    )
    return system_prompt, user_prompt
