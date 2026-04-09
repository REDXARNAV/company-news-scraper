from app.orchestrator import collect_company_news


def test_orchestrator():
    result = collect_company_news("Microsoft", 30, limit=5)

    print("\nCompany:", result["company"])
    print("Days:", result["days"])
    print("Total articles:", result["total_articles"])
    print("Articles returned:", result["articles_returned"])

    if result["articles"]:
        print("\nSample article:\n")
        for key, value in result["articles"][0].items():
            print(f"{key}: {value}")
    else:
        print("\nNo articles returned.")


if __name__ == "__main__":
    test_orchestrator()
