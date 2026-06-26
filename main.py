from backend.core.model_loader import model
from backend.db.chroma_store import  query_chunks
from pathlib import Path
from backend.core.model_loader import model
from backend.db.chroma_store import query_chunks
from backend.generation.prompt_builder import build_prompt
from backend.generation.llm import generate_answer

query = input("Ask: ")

query_embedding = model.encode(query).tolist()

results = query_chunks(query_embedding)

prompt = build_prompt(query, results)

answer = generate_answer(prompt)

print("\nAnswer:")
print(answer)



print("\nSources:")
for chunk in results:
    print(f"{chunk['document']} | Page {chunk['page']}")