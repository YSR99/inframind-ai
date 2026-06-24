

def embed_chunks(chunks , model):

    embedding_chunks = []
    for chunk in chunks:
        embedding = model.encode(chunk["text"])

        embedding_chunks.append({
            "chunk_id": chunk["chunk_id"],
            "page": chunk["page"],
            "text": chunk["text"],
            "embedding": embedding

        })
    return embedding_chunks


