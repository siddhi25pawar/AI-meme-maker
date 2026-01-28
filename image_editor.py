from PIL import Image, ImageDraw, ImageFont
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def add_text(category, image_name, text, position="top"):
    path = os.path.join(BASE_DIR, "templates", category, image_name)
    img = Image.open(path).convert("RGB")
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype(os.path.join(BASE_DIR, "assets/fonts/arial.ttf"), 42)
    except:
        font = ImageFont.load_default()

    if position == "top":
        xy = (40, 30)
    elif position == "center":
        xy = (40, img.height // 2)
    else:
        xy = (40, img.height - 120)

    draw.text(xy, text, fill="white", font=font)
    return img