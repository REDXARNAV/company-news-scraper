from playwright.sync_api import sync_playwright
from datetime import datetime, timedelta
import time


def fetch_playwright_articles(company: str, days: int):
    query = f"{company} news"
    url = f"https://news.google.com/search?q={query}&hl=en-IN&gl=IN&ceid=IN:en"

    articles = []
    cutoff = datetime.utcnow() - timedelta(days=days)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url, timeout=60000)
        page.wait_for_load_state("networkidle")

        
        page.click("body")
        time.sleep(2)

        # Scroll to load articles
        for _ in range(6):
            page.mouse.wheel(0, 4000)
            time.sleep(1)

        
        raw_articles = page.evaluate("""
            () => {
                const results = [];
                document.querySelectorAll("a").forEach(a => {
                    const href = a.getAttribute("href");
                    const title = a.getAttribute("aria-label") || a.textContent;
                    if (!href || !title) return;
                    if (!href.includes("/articles/")) return;
                    results.push({ title: title.trim(), href });
                });
                return results;
            }
        """)

        for item in raw_articles:
            full_url = (
                item["href"]
                if item["href"].startswith("http")
                else f"https://news.google.com{item['href'].lstrip('.')}"
            )

            articles.append({
                "title": item["title"],
                "link": full_url,
                "published": None,
                "source": "playwright"
            })

        browser.close()

    return articles
