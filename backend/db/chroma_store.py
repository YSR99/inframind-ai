import chromadb
client = chromadb.PersistentClient(path = "./chroma_db")
collection = client.get_or_create_collection(name="documents")

def stored_chunks(embedded_chunks, document_name):
    ids = []
    documents = []
    metadatas = []
    embeddings = []

    for chunk in embedded_chunks:
        ids.append(f'chunk_{chunk["chunk_id"]}')
        documents.append(chunk["text"])
        embeddings.append(chunk["embedding"])
        metadatas.append({"page": chunk["page"], "document": document_name})

    collection.add(
        ids = ids,
        documents=documents,

        metadatas= metadatas,
        embeddings= embeddings

        
    )

def clear_collection():
    global collection

    print(f"Before: {collection.count()}")

    # Delete the entire collection
    client.delete_collection(name="documents")

    # Create a fresh empty collection
    collection = client.get_or_create_collection(name="documents")

    print(f"After: {collection.count()}")


def query_chunks(query_embedding):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=6
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    formatted_results = []

    for doc, meta in zip(documents, metadatas):
        formatted_results.append({
            "text": doc,
            "page": meta["page"],
            "document": meta["document"]
        })

    return formatted_results