import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)

from backend.core.model_loader import model
from backend.ingestion.pdf_parser import extract_text_from_pdf
from backend.ingestion.chunker import chunk_text
from backend.embeddings.embedder import embed_chunks
from backend.db.chroma_store import stored_chunks

from pathlib import Path

path = "/Users/rana/Desktop/inframind-ai/data/raw/sample_report.pdf"
document_name = Path(path).name


pdf_text = extract_text_from_pdf(path)

chunks = chunk_text(pdf_text)

embedded_chunks = embed_chunks(chunks, model)

stored_chunks(embedded_chunks, document_name)

