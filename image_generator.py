import requests
import os
from PIL import Image
import io

API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

HEADERS = {
    "Authorization": f"Bearer {os.getenv('HF_API_TOKEN')}"
}

def generate_image(prompt):
    response = requests.post(
        API_URL,
        headers=HEADERS,
        json={"inputs": prompt},
        timeout=120
    )

    if response.headers.get("content-type") != "image/png":
        raise ValueError("Model not ready")

    return Image.open(io.BytesIO(response.content))