import requests

from config.settings import (
    LLM_MODEL,
    OPENROUTER_API_KEY,
)


def generate_answer(prompt):
    """Send the RAG prompt to the LLM and return its response."""

    if not OPENROUTER_API_KEY:
        raise ValueError("OpenRouter API key is missing.")

    if not LLM_MODEL:
        raise ValueError("LLM model is not configured.")

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": LLM_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    answer = result["choices"][0]["message"]["content"]

    return answer