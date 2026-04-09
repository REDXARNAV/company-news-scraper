from fastapi import FastAPI, Query
from app.orchestrator import collect_company_news

app = FastAPI(
    title="Company News Intelligence API",
    description="Fetches latest company news with summary, sentiment and keywords",
    version="1.0.0"
)


@app.get("/news")
def get_company_news(
    company: str = Query(..., description="Company name to search"),
    days: int = Query(30, description="Number of past days to search"),
    limit: int = Query(5, description="Number of articles to return")
):
    """
    Fetch news articles for a given company.
    """

    result = collect_company_news(
        company=company,
        days=days,
        limit=limit
    )

    return result
