"""Prompt construction and LLM answer generation."""
from google import genai
from .config import GEMINI_API_KEY, CHAT_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)

def build_messages(question: str,retrieved_records: list[dict]) -> str:
    """Build a prompt using the question and retrieved FAQ records."""

    print("DEBUG TYPE:", type(retrieved_records))
    print("DEBUG DATA:", retrieved_records)
    print("DEBUG FIRST ITEM:", retrieved_records[0] if retrieved_records else "EMPTY")
    context_parts = []

    for item in retrieved_records:
        record = item["record"]

        context_parts.append(
            f"FAQ Question: {record['question']}\n"
            f"FAQ Answer: {record['answer']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a helpful FAQ assistant.

Answer the user's question using ONLY the provided context.
If the context does not contain the answer, say:
"I don't have enough information."

Never invent facts.

Context:
{context}

User Question:
{question}

Answer:
"""
    return prompt

def generate_answer(question: str,retrieved_records: list[dict]) -> str:
    """Generate an answer using Gemini."""

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    if not retrieved_records:
        return "Sorry, I could not find relevant information."

    prompt = build_messages(question, retrieved_records)

    try:
        response = client.models.generate_content(
            model=CHAT_MODEL,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response")

        return response.text.strip()

    except Exception as error:
        raise RuntimeError(
            f"Answer generation failed: {error}"
        ) from error
