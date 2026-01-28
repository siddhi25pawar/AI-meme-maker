import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://router.huggingface.co/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {os.getenv('HF_API_TOKEN')}",
    "Content-Type": "application/json"
}

def generate_caption(topic, mode):
    payload = {
        "model": "mistralai/Mistral-7B-Instruct-v0.2",
        "messages": [
            {
                "role": "system",
                "content": "You are a creative meme and poster caption generator for students."
            },
            {
                "role": "user",
                "content": f"""
Generate a {mode} meme or poster caption for the topic "{topic}".

Rules:
- 1 or 2 lines only
- Catchy and original
- Student-friendly
- No explanation
"""
            }
        ],
        "max_tokens": 50
    }

    response = requests.post(API_URL, headers=HEADERS, json=payload)
    data = response.json()

    # SAFE RESPONSE HANDLING
    try:
        return data["choices"][0]["message"]["content"].strip()
    except Exception:
        return "⚠️ Model busy. Please click Generate again."