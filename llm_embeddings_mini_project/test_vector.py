from src.faq_assistant.vector_store import VectorStore
store = VectorStore()

store.add(
    {"id": 1, "question": "What is Python?"},
    [1.0, 0.0, 0.0]
)

store.add(
    {"id": 2, "question": "What is AI?"},
    [0.0, 1.0, 0.0]
)

store.add(
    {"id": 3, "question": "What is coding?"},
    [0.9, 0.1, 0.0]
)

results = store.search([1.0, 0.0, 0.0], top_k=2)

for result in results:
    print(result)
