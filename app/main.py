from fastapi import FastAPI
from app.rag_pipeline import RAGPipeline

app = FastAPI()
rag = RAGPipeline()

@app.get("/")
def home():
    return {"message": "Self-Correcting RAG System Running"}

@app.post("/query")
def query(q : str):
    return{
        "query" : q,
        "answer": rag.generate_answer(q)
    }