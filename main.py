from sentence_transformers import SentenceTransformer
from backend.embeddings.embedder import embed_chunks
model = SentenceTransformer("all-MiniLM-L6-v2")
from backend.ingestion.pdf_parser import extract_text_from_pdf
from backend.ingestion.chunker import chunk_text
from backend.retrieval.retriever import retrieve_top
pdf_text = extract_text_from_pdf("/Users/rana/Desktop/inframind-ai/data/raw/OS.pdf")

chunks = chunk_text(pdf_text)
print("Total Chunks:", len(chunks))
embedded_chunks = embed_chunks(chunks, model)

query = "What is OS"
query_embedding = model.encode(query)
results = retrieve_top(query_embedding,embedded_chunks, k=5 )


for result in results:
    print("\n====================")
    print("Score:", result["score"])
    print("Page:", result["page"])
    print("Chunk:", result["chunk_id"])
    print(result["text"][:500])