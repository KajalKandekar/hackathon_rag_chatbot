from pathlib import Path
import time
import json

import torch
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

from vector_store import VectorStore
from utils import build_rag_prompt

DATA_DIR = Path("data")
INDEX_DIR = DATA_DIR / "index"
INDEX_PATH = INDEX_DIR / "faiss.index"
METADATA_PATH = INDEX_DIR / "metadata.json"

EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
GEN_MODEL_NAME = "google/flan-t5-small"
TOP_K = 5

app = FastAPI(title="RAG Chatbot")

class QueryRequest(BaseModel):
    question: str


def load_generation_pipeline(model_name: str):
    device = 0 if torch.cuda.is_available() else -1
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return pipeline(
        "text2text-generation",
        model=model,
        tokenizer=tokenizer,
        device=device,
        clean_up_tokenization_spaces=True,
    )


def load_vector_store():
    return VectorStore(index_path=INDEX_PATH, meta_path=METADATA_PATH)


@app.on_event("startup")
def startup_event():
    global embed_model, rag_generator, vector_store
    if not DATA_DIR.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    embed_model = SentenceTransformer(EMBED_MODEL_NAME)
    rag_generator = load_generation_pipeline(GEN_MODEL_NAME)
    vector_store = load_vector_store()


@app.post("/api/query")
def query(request: QueryRequest):
    if vector_store.index is None or vector_store.count() == 0:
        raise HTTPException(status_code=503, detail="Vector store is empty. Run ingestion first.")

    start_time = time.perf_counter()
    question = request.question.strip()
    query_embedding = embed_model.encode(question, convert_to_numpy=True, normalize_embeddings=True)
    ids, scores = vector_store.search(query_embedding, top_k=TOP_K)

    retrieved = []
    for idx, score in zip(ids, scores):
        if idx < 0 or idx >= vector_store.count():
            continue
        metadata = vector_store.metadatas[idx]
        retrieved.append(
            {
                "source": metadata.get("source"),
                "page": metadata.get("page"),
                "chunk_id": metadata.get("chunk_id"),
                "text": metadata.get("text"),
                "score": float(score),
            }
        )

    if not retrieved:
        raise HTTPException(status_code=404, detail="No relevant chunks found.")

    prompt = build_rag_prompt(question, retrieved)
    answer_generation = rag_generator(prompt, max_new_tokens=256, do_sample=False)
    answer_text = answer_generation[0]["generated_text"].strip()
    if prompt in answer_text:
        answer_text = answer_text.replace(prompt, "").strip()
    latency_ms = (time.perf_counter() - start_time) * 1000

    payload = {
        "question": question,
        "answer": answer_text,
        "sources": [f"{item['source']} (page {item['page']})" for item in retrieved],
        "retrieved": retrieved,
        "latency_ms": int(latency_ms),
    }
    return JSONResponse(content=payload)


@app.get("/api/status")
def status():
    return {
        "vector_store_size": vector_store.count() if vector_store.index is not None else 0,
        "index_exists": INDEX_PATH.exists() and METADATA_PATH.exists(),
        "embedding_model": EMBED_MODEL_NAME,
        "generation_model": GEN_MODEL_NAME,
    }


@app.get("/")
def serve_root():
    return FileResponse(Path("ui") / "index.html")


app.mount("/", StaticFiles(directory="ui", html=False), name="ui")

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
