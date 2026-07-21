import requests

BASE_URL = "https://inframind-ai-production.up.railway.app"


def upload_document(uploaded_file):
    """
    Uploads a PDF to the backend.
    """

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
            "application/pdf"
        )
    }

    response = requests.post(
        f"{BASE_URL}/upload-pdf",
        files=files
    )

    response.raise_for_status()

    return response.json()


def ask_question(question):
    """
    Sends a question to the backend and returns the answer.
    """

    payload = {
        "question": question
    }

    response = requests.post(
        f"{BASE_URL}/ask",
        json=payload
    )

    response.raise_for_status()

    return response.json()