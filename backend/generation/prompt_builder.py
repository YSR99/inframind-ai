def build_prompt(query, retrieved_chunks):
    context = "\n\n".join(
        [
            f"[Page {chunk['page']}]\n{chunk['text']}"
            for chunk in retrieved_chunks
        ]
    )

    prompt = f"""
You are InfraMind AI, a document intelligence assistant.

Answer ONLY using the provided context.

If answer is not in context, say:
"I could not find this in the document."

Context:
{context}

Question:
{query}

Answer:
"""
    return prompt