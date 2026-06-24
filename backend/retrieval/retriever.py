from backend.retrieval.similarity import cosine_similarity
def retrieve_top(query_embed, embed_chunks, k = 3):
    result = []
    for chunk in embed_chunks:
        score  = cosine_similarity(chunk["embedding"], query_embed)
        result.append({
    "score": score,
    "chunk_id": chunk["chunk_id"],
    "page": chunk["page"],
    "text": chunk["text"]
})
    result.sort(key=lambda x: x["score"], reverse=True)
    return result[:k]
