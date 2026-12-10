
import ollama

from embeddings import generate_embeddings
from vector_db import search_chunks

LLM_MODEL = "llama3.1:8b"


def ask_question(question: str) -> dict:

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    # 1. Generate embedding for user question
    query_embedding = generate_embeddings([question])[0]

    # 2. Retrieve relevant document chunks
    results = search_chunks(query_embedding, top_k=10)

    if not results:
        return {
            "answer": "I couldn't find relevant information in the company documents.",
            "sources": []
        }

    # 3. Build context from retrieved chunks
    context = "\n\n".join(
        result["text"] for result in results
    )

    # 4. Prepare LLM prompt
    prompt = f"""
You are a company information assistant.

Answer the user's question using ONLY the
information provided in the context below.

Rules:
- Do not invent company information.
- If the answer is not available in the context,
  clearly say that you don't have enough information.
- Keep answers clear and concise.

Company Information:
{context}

User Question:
{question}

Answer:
"""

    # 5. Generate response using Ollama
    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    # 6. Return answer and source information
    sources = [
        {
            "filename": result["metadata"]["source"],
            "distance": result["distance"]
        }
        for result in results
    ]

    return {
        "answer": answer,
        "sources": sources
    }
