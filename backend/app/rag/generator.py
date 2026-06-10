# rag/generator.py

import requests

OLLAMA_URL = "http://ollama:11434/api/generate"

def generate_answer(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]