from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


SUPPORTED_CITIES = {"tokyo", "bangkok", "barcelona", "reykjavik"}


class DestinationRetriever:

    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )
        self.document_vectors = self.vectorizer.fit_transform(
            [chunk["content"] for chunk in chunks]
        )

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        if not query.strip():
            return []

        query_lower = query.lower()

        requested_cities = [
            city for city in SUPPORTED_CITIES
            if re.search(r"\b" + re.escape(city) + r"\b", query_lower)
        ]

        # A destination must be explicitly identified.
        if not requested_cities:
            return []

        allowed_indices = [
            i for i, chunk in enumerate(self.chunks)
            if chunk["city"].lower() in requested_cities
        ]

        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        ranked_indices = sorted(
            allowed_indices,
            key=lambda i: scores[i],
            reverse=True
        )

        results = []

        for index in ranked_indices:
            if scores[index] <= 0:
                continue

            result = self.chunks[index].copy()
            result["score"] = float(scores[index])
            results.append(result)

            if len(results) >= top_k:
                break

        return results
