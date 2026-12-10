
import ollama

EMBEDDING_MODEL = "nomic-embed-text"

def generate_embeddings(chunks: list[str]) -> list[list[float]]:

    if not chunks:
        return []

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=chunks
    )

    return response["embeddings"]
