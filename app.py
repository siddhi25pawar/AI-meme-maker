import streamlit as st
import os
import io
from PIL import Image, ImageDraw

from utils.caption_generator import generate_caption
from utils.image_editor import add_text
from utils.image_generator import generate_image

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Meme & Poster Creator", layout="wide")

# ---------------- LOAD CSS ----------------
with open("assets/css/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("🎨 AI Meme & Poster Creator")

# ---------------- TABS ----------------
tab1, tab2, tab3 = st.tabs([
    "😂 Meme & Poster Templates",
    "📤 Custom Upload",
    "🤖 AI Image Generator"
])

# ======================================================
# TAB 1: MEME & POSTER TEMPLATES
# ======================================================
with tab1:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    topic = st.text_input("Topic", placeholder="exam stress, college fest")
    mode = st.selectbox("Style", ["Funny", "Professional", "Event", "Sarcastic"])
    category = st.radio("Type", ["memes", "posters"], horizontal=True)
    position = st.radio("Text Position", ["top", "center", "bottom"], horizontal=True)

    template_path = f"templates/{category}"
    files = os.listdir(template_path)
    selected = st.selectbox("Choose Template", files)

    st.image(f"{template_path}/{selected}", caption="Selected Template", width=400)

    if st.button("🚀 Generate Meme / Poster"):
        with st.spinner("Generating caption..."):
            caption = generate_caption(topic, mode)

        final_img = add_text(category, selected, caption, position)

        st.image(final_img, use_container_width=True)

        buf = io.BytesIO()
        final_img.save(buf, format="PNG")
        st.download_button(
            "⬇ Download Image",
            buf.getvalue(),
            file_name="generated_image.png",
            mime="image/png"
        )

    st.markdown('</div>', unsafe_allow_html=True)

# ======================================================
# TAB 2: CUSTOM IMAGE UPLOAD
# ======================================================
with tab2:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    upload = st.file_uploader("Upload your image", type=["jpg", "png"])
    text = st.text_area("Enter your caption")

    if upload and text:
        img = Image.open(upload).convert("RGB")
        draw = ImageDraw.Draw(img)
        draw.text((40, 40), text, fill="white")

        st.image(img, caption="Custom Meme / Poster", use_container_width=True)

        buf = io.BytesIO()
        img.save(buf, format="PNG")
        st.download_button(
            "⬇ Download Custom Image",
            buf.getvalue(),
            file_name="custom_image.png",
            mime="image/png"
        )

    st.markdown('</div>', unsafe_allow_html=True)

# ======================================================
# TAB 3: AI IMAGE GENERATOR (STABLE DIFFUSION)
# ======================================================
with tab3:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.info("⚠️ AI Image Generation may be slow or unavailable on free tier.")

    prompt = st.text_input(
        "Describe the image",
        "funny student studying at night, meme style"
    )

    if st.button("🎨 Generate AI Image"):
        try:
            with st.spinner("Generating image (may take 30–60 seconds)..."):
                img = generate_image(prompt)
                st.image(img, use_container_width=True)

        except Exception:
            st.error("❌ AI image model is busy or unavailable. Try again later.")

    st.markdown('</div>', unsafe_allow_html=True)