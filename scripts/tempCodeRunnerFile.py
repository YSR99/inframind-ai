import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)


from backend.ingestion.pdf_parser import extract_text_from_pdf
pdf_path = "/Users/rana/Desktop/inframind-ai/data/raw/sample_report.pdf"
pages = extract_text_from_pdf(pdf_path)

print(len(pages))
print(pages[0]["text"][:100])