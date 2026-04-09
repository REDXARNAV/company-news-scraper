import feedparser
from datetime import datetime, timedelta
from urllib.parse import quote
from bs4 import BeautifulSoup


def fetch_rss_articles(company: str, days: int):
    encoded_company = quote(company)

    rss_url = (
        f"https://news.google.com/rss/search?"
        f"q={encoded_company}+when:{days}d&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(rss_url)
    cutoff_date = datetime.utcnow() - timedelta(days=days)

    articles = []

    for entry in feed.entries:

        
        if not hasattr(entry, "published_parsed") or not entry.published_parsed:
            continue

        published = datetime(*entry.published_parsed[:6])

        if published < cutoff_date:
            continue

        # Clean summary 
        summary_html = entry.get("summary", "")
        soup = BeautifulSoup(summary_html, "html.parser")
        clean_summary = soup.get_text(separator=" ", strip=True)

        articles.append({
            "title": entry.title,
            "link": entry.link,
            "published": published.isoformat(),
            "source": "rss",
            "summary": clean_summary
        })

    return articles
