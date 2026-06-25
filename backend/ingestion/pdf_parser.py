import fitz
import re 

import re

def clean_text(text: str) -> str:
    if not text:
        return ""
    
    noise_patterns = [
        r"(?i)Page\s+\d+(?:\s+of\s+\d+)?",  
        r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",     
    ]
    
    combined_noise_regex = re.compile("|".join(noise_patterns))
    
    cleaned_lines = []
    for line in text.splitlines():
        line = combined_noise_regex.sub("", line)
        
        line = re.sub(r'[ \t]+', ' ', line).strip()
        
        if line and line not in [".", "-", "•"]:
            cleaned_lines.append(line)
            
    text = "\n".join(cleaned_lines)
    
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    return text.strip()





def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)

    pages = []

    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text = page.get_text()
        text = clean_text(text)

        pages.append({
            "page": page_num + 1,
            "text": text
        })

    return pages