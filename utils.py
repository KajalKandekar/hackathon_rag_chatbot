import re
from pathlib import Path
from typing import List, Dict

import fitz
import pytesseract
from langdetect import detect
from PIL import Image


def extract_text_from_pdf(pdf_path: Path) -> List[Dict]:
    doc = fitz.open(pdf_path)
    pages = []
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text = page.get_text("text")
        if not text or len(text.strip()) < 50:
            pix = page.get_pixmap(dpi=200)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            text = pytesseract.image_to_string(img)
        pages.append({"page": page_num + 1, "text": text})
    return pages


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return ""
    if len(lines) > 4 and all(re.match(r"^\d+$", line) for line in lines[-2:]):
        lines = lines[:-2]
    cleaned = "\n".join(lines)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip()


def detect_language(text: str) -> str:
    try:
        return detect(text)
    except Exception:
        return "unknown"


def chunk_page(text: str, page_number: int, chunk_size: int = 500, overlap: int = 100) -> List[str]:
    tokens = text.split()
    if len(tokens) <= chunk_size:
        return [text]
    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        chunk = " ".join(tokens[start:end])
        chunks.append(chunk)
        if end == len(tokens):
            break
        start += chunk_size - overlap
    return chunks


def build_rag_prompt(question: str, retrieved: List[Dict]) -> str:
    prompt = "Use the following extracted content from PDFs to answer the question. Cite sources with PDF filename and page number. If the answer is unknown, say you cannot find it.\n\n"
    for idx, item in enumerate(retrieved, start=1):
        prompt += f"Source {idx}: ({item['source']}, page {item['page']})\n{item['text']}\n\n"
    prompt += f"Question: {question}\nAnswer:"
    return prompt
