# InfraMind AI

A RAG-based PDF question-answering app. Upload a PDF, ask questions about it, get answers grounded in the actual document content with page citations — not the model just making stuff up.

Built this to go deeper than the typical "chat with your PDF" demo — focused on getting retrieval quality and citation accuracy right, since that's usually where these projects fall apart.

## How it works

Upload a PDF → it gets parsed and split into chunks → chunks are embedded and stored in ChromaDB → when you ask a question, the most relevant chunks are pulled via semantic search → OpenAI generates an answer using only that retrieved context → you get the answer plus the page numbers it came from.

## Stack

**Backend:** FastAPI, ChromaDB, Sentence Transformers, PyMuPDF, OpenAI API
**Frontend:** Streamlit

## Project structure

```
inframind-ai/
├── backend/
│   ├── api/
│   ├── services/
│   ├── database/
│   ├── utils/
│   └── schemas/
├── frontend/
│   ├── app.py
│   └── api.py
├── chroma_db/
├── data/
├── main.py
└── requirements.txt
```

## Running it locally

```bash
git clone https://github.com/<your-username>/inframind-ai.git
cd inframind-ai
python -m venv venv
source venv/bin/activate   # venv\Scripts\activate on Windows
pip install -r requirements.txt
```

Add a `.env` file with:
```
OPENROUTER_API_KEY =your_api_key
```

Run the backend:
```bash
uvicorn main:app --reload
```

Run the frontend (separate terminal):
```bash
streamlit run frontend/app.py
```

## What's next

- Multi-document support
- Hybrid search (keyword + semantic, not just semantic)
- Similarity threshold for retrieval so it doesn't force an answer from weak matches
- Docker setup
- Streaming responses
- Chat history

## License

MIT
