"""Connect retrieval and generation into a RAG pipeline."""
from faq_assistant.retriever import retrieve_context
from .llm import generate_answer
from .config import TOP_K

def answer_question(question: str, vector_store) -> dict:
    """TODO 6: Retrieve context, generate answer, and return answer + sources.
    Suggested shape: {"answer": "...", "sources": [{"id": 1, "score": 0.8}]}
    Add a fallback when no useful context is found.
    """
    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    # Retrieve relevant FAQs
    results = retrieve_context(
        question,
        vector_store,
        top_k=TOP_K
    )

    # Handle no results
    if not results:
        return {
            "answer": "Sorry, I could not find relevant information.",
            "sources": []
        }

    # pass results list,NOT context string

    answer = generate_answer(question, results)

    # Prepare sources
    sources = [
        {
            "id": item["record"]["id"],
            "score": item["score"]
        }
        for item in results
    ]

    return {
        "answer": answer,
        "sources": sources
    }
    
