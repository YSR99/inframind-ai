from pathlib import Path

from backend.core.model_loader import model
from backend.ingestion.pdf_parser import extract_text_from_pdf
from backend.ingestion.chunker import chunk_text
from backend.embeddings.embedder import embed_chunks
from backend.db.chroma_store import stored_chunks, query_chunks
from backend.generation.prompt_builder import build_prompt
from backend.generation.llm import generate_answer

from backend.db.chroma_store import clear_collection
class RAGService:
    def __init__(self):
        self.model = model
        print("RAG Service initialized")

    def process_document(self, path):
        print("Clearing old collection...")
        clear_collection()
        print("Collection cleared.")
        
        try:
            document_name = Path(path).name

            pdf_text = extract_text_from_pdf(path)
            chunks = chunk_text(pdf_text)
            embedded_chunks = embed_chunks(chunks, self.model)

            stored_chunks(embedded_chunks, document_name)

            return {
                "status": "success",
                "document_name": document_name,
                "chunks_processed": len(chunks)
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }

    def ask(self, query):

        if not query.strip():
            return {
                "status": "error",
                "message": "Question cannot be empty."
            }

        try:
            query_embedding = self.model.encode(query).tolist()

            results = query_chunks(query_embedding)

            prompt = build_prompt(query, results)

            answer = generate_answer(prompt)

            sources = [
                {
                    "document": chunk["document"],
                    "page": chunk["page"]
                }
                for chunk in results
            ]

            return {
                "answer": answer,
                "sources": sources
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }