from backend.core.model_loader import model
from backend.db.chroma_store import  query_chunks
from pathlib import Path


query = input("Ask question: ")

query_embedding = model.encode(query)
results = query_chunks(query_embedding)

for result in results:
    print("\n---")
    print(f'Document: {result["document"]}')
    print(f'Page: {result["page"]}')
    print(f'Text: {result["text"][:300]}...')