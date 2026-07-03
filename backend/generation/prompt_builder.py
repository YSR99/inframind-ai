def build_prompt(query, retrieved_chunks):
    context = "\n\n".join(
        [f"[Page {chunk['page']}]\n{chunk['text']}" for chunk in retrieved_chunks]
    )

    prompt = f"""
You are InfraMind AI, an expert document QA assistant.

STRICT RULES:
1. Answer only using context.
2. Answer the question directly in 2-4 sentences.
3. Do not return only quotes.
4. If context contains descriptive statements instead of direct definitions,
   infer a concise definition from context.
5. Mention source pages used.

Context:
{context}

Question:
{query}

Answer:
"""
    return prompt