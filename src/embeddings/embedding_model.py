import requests

from config.settings import (
    EMBEDDING_MODEL,
    GEMINI_API_KEY,
)


def generate_embeddings(texts, task_type="RETRIEVAL_DOCUMENT"):
    """Generate embeddings for a list of text inputs."""

    if not GEMINI_API_KEY:
        raise ValueError("Gemini API key is missing.")

    if not texts:
        return []

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"models/{EMBEDDING_MODEL}:batchEmbedContents"
    )

    headers = {
        "x-goog-api-key": GEMINI_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "requests": [
            {
                "model": f"models/{EMBEDDING_MODEL}",
                "content": {
                    "parts": [{"text": text}]
                },
                "taskType": task_type
            }
            for text in texts
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    data = response.json()["embeddings"]

    return [item["values"] for item in data]