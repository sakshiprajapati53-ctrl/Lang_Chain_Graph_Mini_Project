"""CLI entry point for the FAQ assistant."""
import json
from pathlib import Path
from src.faq_assistant.config import validate_config
from src.faq_assistant.embeddings import create_embedding
from src.faq_assistant.vector_store import VectorStore
from src.faq_assistant.pipeline import answer_question

DATA_PATH = Path(__file__).parent / "data" / "faq.json"

def build_vector_store() -> VectorStore:
    with DATA_PATH.open("r", encoding="utf-8") as file:
        faqs = json.load(file)
    store = VectorStore()
    for faq in faqs:
        text = f"Question: {faq['question']}\nAnswer: {faq['answer']}"
        store.add(faq, create_embedding(text))
    return store

def main():
    validate_config()
    print("Building FAQ knowledge base...")
    store = build_vector_store()
    print("Ready! Ask a question, or type 'exit' to quit.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not question:
            print("Please enter a question.")
            continue
        result = answer_question(question, store)
        print(f"\nAssistant: {result['answer']}")
        print("\nSources:")
        for source in result["sources"]:
            print(f"- FAQ #{source['id']} (similarity: {source['score']:.3f})")

if __name__ == "__main__":
    main()
