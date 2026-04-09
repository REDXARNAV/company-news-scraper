from sklearn.feature_extraction.text import TfidfVectorizer


def extract_keywords(text: str, top_k: int = 5):
    if not text or len(text.strip()) < 20:
        return []

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=20
    )

    tfidf_matrix = vectorizer.fit_transform([text])
    feature_names = vectorizer.get_feature_names_out()

    scores = tfidf_matrix.toarray()[0]
    scored = list(zip(feature_names, scores))

    sorted_keywords = sorted(scored, key=lambda x: x[1], reverse=True)

    return [word for word, score in sorted_keywords[:top_k]]
