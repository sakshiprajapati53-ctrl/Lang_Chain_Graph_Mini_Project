from google import genai
from .config import GEMINI_API_KEY,EMBEDDING_MODEL

#create genai client
client = genai.Client(api_key=GEMINI_API_KEY)

def create_embedding(text:str)->list[float]:
    "convert text into numerical vector"
    if not text or not text.strip():
        raise ValueError("text cann't be empty")

    try:
        response = client.models.embed_content(
            model = EMBEDDING_MODEL,
            contents = text
        )

        embedding = response.embeddings[0].values
        return list(embedding)

    except Exception as error:
        raise RuntimeError(
            f"Embedding generation failed: {error}"
            )from error
