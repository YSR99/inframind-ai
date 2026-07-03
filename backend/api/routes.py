
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, project_root)


from fastapi import APIRouter
from backend.schemas.rag_schema import QuestionRequest
from backend.services.rag_service import RAGService
from fastapi import UploadFile, File

router = APIRouter()

rag_service = RAGService()




@router.post("/ask")
def ask_question(request: QuestionRequest):
    return rag_service.ask(request.question)

@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...) ):
    file_path = f"data/raw/{file.filename}"

    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    result = rag_service.process_document(file_path)
    return result