from transformers import pipeline

# Lightweight summarizer
_summarizer = pipeline(
    "text2text-generation",
    model="t5-small",
    tokenizer="t5-small"
)

def summarize_text(text: str) -> str:
    """
    Generate short summary using T5-small.
    """
    if not text or len(text) < 50:
        return text

    try:
        prompt = "summarize: " + text[:512]

        result = _summarizer(
            prompt,
            max_length=120,
            min_length=40,
            do_sample=False
        )

        return result[0]["generated_text"]

    except Exception:
        return text
