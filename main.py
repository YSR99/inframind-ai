from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "InfraMind AI running"}

app.include_router(router, prefix="/rag")
