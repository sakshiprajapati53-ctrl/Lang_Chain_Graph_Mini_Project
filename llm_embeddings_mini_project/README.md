# LLM + Models + Embeddings: AI FAQ Assistant

Build a semantic FAQ assistant with embeddings, similarity search, an LLM, and a small RAG pipeline.

## Setup (Windows PowerShell)
```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
Copy-Item .env
```
Add your API key to `.env`. Never share or upload this file.

## Run
```powershell
python main.py
```
Tests:
```powershell
python -m pytest
```

## Project structure
- `data/faq.json`: starter knowledge base
- `config.py`: model names and settings
- `embeddings.py`: text embeddings
- `vector_store.py`: cosine similarity and in-memory vector store
- `retriever.py`: semantic retrieval
- `llm.py`: prompts and answer generation
- `pipeline.py`: RAG pipeline
- `main.py`: command-line app
- `tests/`: starter tests

## Assignment — complete in order

### Task 1: Models and configuration
1. Identify the chat model and embedding model in `config.py`.
2. Explain why the project uses two different models.
3. Complete `validate_config()` to check for a missing API key and invalid TOP_K.

### Task 2: Embeddings
1. Complete `create_embedding()` in `embeddings.py`.
2. Call the configured embedding model.
3. Return a non-empty list of floats.
4. Handle empty text, missing key, and API errors.

### Task 3: Vector store
1. Implement cosine similarity using dot product divided by vector magnitudes.
2. Handle unequal vector lengths and zero vectors.
3. Implement `search()` to return the highest-scoring `top_k` records first.

### Task 4: Retrieval
Complete `retrieve_context()`: embed the question, search the vector store, and return matching records with scores.

### Task 5: LLM and prompts
1. Complete `build_messages()`.
2. Include a system instruction to use only supplied context and admit when the answer is not present.
3. Complete `generate_answer()` using the chat completion API.

### Task 6: RAG pipeline
Complete `answer_question()` to connect retrieval and generation. Return an answer and source FAQ IDs/scores. Add a fallback when no relevant context exists.

### Task 7: Extend and evaluate
1. Add 10 FAQs to `data/faq.json`.
2. Try 5 questions phrased differently from the stored FAQs.
3. Compare top-1 and top-3 retrieval.
4. Change the chat model and compare output quality.
5. Add tests for empty queries, missing context, and invalid vectors.

## Concepts you must be able to explain
LLM, chat model, embedding model, tokens, temperature, prompt, vector, vector dimensions, cosine similarity, vector store, semantic search, RAG, context grounding, hallucination.

The TODOs are intentional. Some tests will fail until you implement the missing functions. Start with Task 1.
