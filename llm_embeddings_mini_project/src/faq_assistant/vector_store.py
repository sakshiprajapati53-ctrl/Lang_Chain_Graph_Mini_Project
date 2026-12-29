import math

def cosine_similarity(vector_a: list[float],vector_b: list[float]) -> float:
    """Calculate similarity between two vectors."""

    if len(vector_a) != len(vector_b):
        raise ValueError("Vectors must have equal dimensions")

    if not vector_a:
        raise ValueError("Vectors cannot be empty")

    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))
    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    similarity = dot_product / (magnitude_a * magnitude_b)
    return similarity

class VectorStore:
    def __init__(self):
        self.records = []

    def add(self, record: dict, embedding: list[float]) -> None:
        """Store record and its embedding."""

        self.records.append({
            "record": record,
            "embedding": embedding
        })

    def search(self,query_embedding: list[float],top_k: int = 3) -> list[dict]:
        """Find most similar records."""

        if top_k < 1:
            raise ValueError("top_k must be at least 1")

        results = []

        for item in self.records:
            score = cosine_similarity(
                query_embedding,
                item["embedding"]
            )
            results.append({
                "record": item["record"],
                "score": score
            })

        results.sort(key=lambda x: x["score"],reverse=True)
        return results[:top_k]
