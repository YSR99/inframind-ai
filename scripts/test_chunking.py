
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)
from backend.ingestion.pdf_parser import extract_text_from_pdf
from backend.ingestion.chunker import chunk_text

pages = extract_text_from_pdf("/Users/rana/Desktop/inframind-ai/data/raw/sample_report.pdf")
chunks = chunk_text(pages)

print(f"Total Pages: {len(pages)}")
print(f"Total Chunks: {len(chunks)}")

print(chunks[0])
print(len(chunks[0]["text"].split()))
print(chunks[50])
print(chunks[200])