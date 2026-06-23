import fitz
import re 

def clean_text ( text):
    text = re.sub(r'\n+' , '\n', text)
    text = re.sub(r'\s+' , ' ', text)
    noise = [
    "Public Disclosure Authorized",
    "WORLD DEVELOPMENT REPORT"
]

    for word in noise:
        text  = text.replace(word ,"")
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