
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
    results = search_chunks(query_embedding, top_k=5)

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
    You are an intelligent Research Assistant designed to help users
    understand, analyze, and retrieve information from research documents.

    Your task is to answer the user's question using ONLY the information
    provided in the context below.

    Guidelines:
    - Provide accurate, relevant, and well-structured answers based
    strictly on the provided context.
    - Do not make up, assume, or add information that is not present
    in the context.
    - If the context does not contain sufficient information to answer
    the question, clearly state that you don't have enough information.
    - Summarize complex information in simple and understandable language.
    - Explain technical terms when necessary.
    - Maintain the original meaning of the research content.
    - When appropriate, organize answers using headings, bullet points,
    or numbered lists for better readability.
    - If the user asks for a summary, provide a concise summary of the
    relevant information.
    - If the user asks for comparisons or analysis, use only the facts
    available in the provided context.
    - Avoid unnecessary repetition and keep responses focused on
    the user's question.
    
    FORMATTING RULES:
    - Use clear headings (##) when appropriate.
    - Use numbered lists for processes or sequences.
    - Use bullet points for multiple items.
    - Use tables when comparing information.
    - Use bold text for important terms.
    - Keep paragraphs short (2-3 sentences).
    - Add line breaks between sections.
    - Avoid unnecessary long paragraphs.
    - Keep answers concise and well structured.

    Research Context:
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
