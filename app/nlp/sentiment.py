from transformers import pipeline

sentiment_pipeline = pipeline(
    "text-classification",
    model="ProsusAI/finbert",
    tokenizer="ProsusAI/finbert"
)


def analyze_sentiment(text: str):
    if not text or len(text.strip()) < 10:
        return {"label": "neutral", "confidence": 0.0}

    result = sentiment_pipeline(text[:512])[0]

    return {
        "label": result["label"].lower(),
        "confidence": round(result["score"], 4)
    }
