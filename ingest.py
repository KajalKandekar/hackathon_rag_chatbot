from pathlib import Path
import json

from sentence_transformers import SentenceTransformer

from utils import (
    extract_text_from_pdf,
    normalize_text,
    detect_language,
    chunk_page,
)
from vector_store import VectorStore

PDF_DIR = Path("data/pdfs")
INDEX_DIR = Path("data/index")
EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
BATCH_SIZE = 64
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def ingest_pdfs(pdf_dir: Path, index_dir: Path):
    pdf_dir.mkdir(parents=True, exist_ok=True)
    index_dir.mkdir(parents=True, exist_ok=True)

    model = SentenceTransformer(EMBED_MODEL_NAME)
    store = VectorStore(
        index_path=index_dir / "faiss.index",
        meta_path=index_dir / "metadata.json",
        dim=model.get_sentence_embedding_dimension(),
    )

    pending_embeddings = []
    pending_metadata = []
    total_chunks = 0

    pdf_files = sorted(pdf_dir.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {pdf_dir}. Add files and rerun.")
        return

    for pdf_path in pdf_files:
        print(f"Processing {pdf_path.name}")
        pages = extract_text_from_pdf(pdf_path)
        language = detect_language("\n".join(page["text"] for page in pages if page["text"]))
        print(f"  detected language: {language}")

        for page in pages:
            cleaned = normalize_text(page["text"])
            if not cleaned:
                continue
            chunks = chunk_page(
                cleaned,
                page_number=page["page"],
                chunk_size=CHUNK_SIZE,
                overlap=CHUNK_OVERLAP,
            )
            for chunk_id, chunk_text in enumerate(chunks, start=1):
                metadata = {
                    "source": pdf_path.name,
                    "page": page["page"],
                    "chunk_id": f"{pdf_path.stem}-{page['page']}-{chunk_id}",
                    "text": chunk_text,
                }
                embedding = model.encode(chunk_text, convert_to_numpy=True, normalize_embeddings=True)
                pending_embeddings.append(embedding)
                pending_metadata.append(metadata)
                total_chunks += 1

                if len(pending_embeddings) >= BATCH_SIZE:
                    store.add_many(pending_embeddings, pending_metadata)
                    pending_embeddings = []
                    pending_metadata = []

        print(f"  indexed pages: {len(pages)}")

    if pending_embeddings:
        store.add_many(pending_embeddings, pending_metadata)
    store.save()
    print(f"Ingestion complete. Total indexed chunks: {total_chunks}")
    print(f"Saved FAISS index to {index_dir}")


if __name__ == "__main__":
    ingest_pdfs(PDF_DIR, INDEX_DIR)
