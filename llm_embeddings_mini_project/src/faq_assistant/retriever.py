"""Retrieve FAQ context relevant to a user question."""
from .embeddings import create_embedding

def retrieve_context(question: str, vector_store, top_k: int = 3) -> list[dict]:
    """TODO 4: Embed the question and search vector_store."""
    if not question or not question.strip():
        raise ValueError("Question cannot be empty")
    
    # Convert question into embedding
    query_embedding = create_embedding(question)

    #Search similar FAQs
    results = vector_store.search(
        query_embedding,
        top_k=top_k
    )
    #Return relevant results
    return results
