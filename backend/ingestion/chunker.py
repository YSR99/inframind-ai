import re


def clean_text(text):
    """
    Clean noisy PDF text.
    Removes extra spaces, repeated newlines, tiny junk lines.
    """
    lines = text.split("\n")
    cleaned_lines = []

    for line in lines:
        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        # Skip tiny junk lines like page numbers
        if len(line) < 3:
            continue

        cleaned_lines.append(line)

    cleaned_text = "\n".join(cleaned_lines)

    # Normalize whitespace
    cleaned_text = re.sub(r"\s+", " ", cleaned_text)

    return cleaned_text


def chunk_text(pages, chunk_size=150, overlap=30):
    """
    Paragraph-aware chunking with overlap.
    """
    chunks = []
    chunk_id = 0

    for page_data in pages:
        page_num = page_data["page"]
        text = page_data["text"]

        # Clean text first
        text = clean_text(text)

        # Split into paragraphs
        # Split into sentences
        paragraphs = re.split(r'(?<=[.!?])\s+', text)

        current_chunk = []

        for para in paragraphs:
            para_words = para.split()
            current_words = sum(len(p.split()) for p in current_chunk)

            # If adding paragraph keeps chunk under limit
            if current_words + len(para_words) <= chunk_size:
                current_chunk.append(para)

            else:
                chunk_text = ". ".join(current_chunk)

                if len(chunk_text.split()) >= 30:
                    chunks.append({
                        "chunk_id": chunk_id,
                        "page": page_num,
                        "text": chunk_text
                    })
                    chunk_id += 1

                # Overlap
                overlap_words = chunk_text.split()[-overlap:]
                overlap_text = " ".join(overlap_words)

                current_chunk = [overlap_text, para]

        # Store remaining chunk
        if current_chunk:
            chunk_text = ". ".join(current_chunk)

            if len(chunk_text.split()) >= 30:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_num,
                    "text": chunk_text
                })
                chunk_id += 1

    return chunks