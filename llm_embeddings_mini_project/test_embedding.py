from src.faq_assistant.embeddings import create_embedding
text = "small life documentry of virat kholi"
result = create_embedding(text)
print("Embedding:",result)
print("Vector length:",len(result))
print("Text embedded susscefully")