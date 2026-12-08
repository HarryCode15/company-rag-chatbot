
from fastapi import FastAPI

app = FastAPI(title="Company RAG Chatbot")

@app.get("/")
def home():
    return {"message": "Company RAG API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}






