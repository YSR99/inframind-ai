
def chunk_text(page , chunk_size = 150 , overlap= 30 ):
    chunks = []
    chunk_id = 0
    
    for page_data in page:
        page_num = page_data["page"]
        text = page_data["text"]

        words = text.split()
        start = 0
        while start < len(words):
            end = start + chunk_size
            chunk_words = words[start:end]
            chunk_text = ' '.join(chunk_words)
            if len(chunk_words) < 30:
              start += chunk_size - overlap
              continue

            chunks.append({
                      "chunk_id": chunk_id,
                "page": page_num,
                "text": chunk_text
            })

            chunk_id +=1
            start += chunk_size - overlap

    return chunks 

       





 


