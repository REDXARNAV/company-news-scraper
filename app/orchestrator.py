from app.collectors.rss_collector import fetch_rss_articles
from app.collectors.content_collector import fetch_article_content
from app.nlp.summarizer import summarize_text
from app.nlp.sentiment import analyze_sentiment
from app.nlp.sentiment_vader import analyze_sentiment_vader
from app.nlp.keywords import extract_keywords


def collect_company_news(company: str, days: int, limit: int = 5):

    rss_articles = fetch_rss_articles(company, days)
    enriched_articles = []

    for article in rss_articles[:limit * 3]:

        print(f"Processing: {article['title']}")

        content = fetch_article_content(article["link"])

        if not content:
            content = article["title"]

        # SUMMARY
        try:
            summary = summarize_text(content)
        except Exception:
            summary = content

        # FINBERT SENTIMENT
        try:
            finbert_sentiment = analyze_sentiment(summary)
        except Exception:
            finbert_sentiment = {"label": "neutral", "confidence": 0.0}

        # VADER SENTIMENT
        try:
            vader_sentiment = analyze_sentiment_vader(summary)
        except Exception:
            vader_sentiment = {"label": "neutral", "confidence": 0.0}

        # KEYWORDS
        try:
            keywords = extract_keywords(summary)
        except Exception:
            keywords = []

        enriched_articles.append({
            "title": article["title"],
            "link": article["link"],
            "published": article["published"],
            "summary": summary,
            "finbert_sentiment": finbert_sentiment,
            "vader_sentiment": vader_sentiment,
            "keywords": keywords
        })

        if len(enriched_articles) >= limit:
            break

    return {
        "company": company,
        "total_articles": len(rss_articles),
        "articles": enriched_articles
    }
