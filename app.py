from pathlib import Path
from urllib.parse import quote
import random
import requests
import streamlit as st

ART_STYLES = {
    "Default": "",
    "Cyberpunk": ", cyberpunk style, neon lights, futuristic",
    "Watercolor": ", soft watercolor painting, delicate brush strokes",
    "Anime": ", anime style, vibrant colors, studio ghibli inspired",
    "Oil Painting": ", classical oil painting, rich textures, renaissance lighting",
    "Pixel Art": ", pixel art, 16-bit retro game style",
    "Fantasy": ", epic fantasy concept art, dramatic lighting",
}

MAGIC_ENHANCE_SUFFIX = (
    ", masterpiece, 8k resolution, highly detailed, "
    "trending on artstation, unreal engine 5 render"
)

SURPRISE_PROMPTS = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A glowing jellyfish cathedral floating above a neon city",
    "A steampunk dragon delivering mail through clouds",
    "A dreamlike library made of crystal and moonlight",
]


def build_image_url(prompt: str, width: int, height: int) -> str:
    encoded_prompt = quote(prompt.strip(), safe="")
    return f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}"


def generate_image(prompt: str, width: int, height: int) -> bytes:
    url = build_image_url(prompt, width, height)
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response.content


def save_image_bytes(image_bytes: bytes, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("wb") as handle:
        handle.write(image_bytes)


st.set_page_config(page_title="AI Image Studio", page_icon="🖼️", layout="centered")
st.title("🖼️ AI Image Studio")
st.caption("Turn your ideas into images — powered by pollinations.ai")

if "last_image" not in st.session_state:
    st.session_state.last_image = None
if "last_file_name" not in st.session_state:
    st.session_state.last_file_name = None
if "last_prompt" not in st.session_state:
    st.session_state.last_prompt = None

st.sidebar.header("⚙️ Settings")

art_style = st.sidebar.selectbox("🎨 Art style", list(ART_STYLES.keys()))
magic_enhance = st.sidebar.checkbox("✨ Enable Magic Enhance")

st.sidebar.subheader("Image size")
width = st.sidebar.slider("Width", min_value=64, max_value=1024, value=512, step=64)
height = st.sidebar.slider("Height", min_value=64, max_value=1024, value=512, step=64)
st.sidebar.caption(f"Output size: **{width} × {height}px**")

prompt_input = st.text_input(
    "Enter a prompt for the image:",
    placeholder="e.g. a futuristic city at sunset",
)

col1, col2 = st.columns(2)
with col1:
    generate_clicked = st.button("🚀 Generate Image", use_container_width=True)
with col2:
    surprise_clicked = st.button("🎲 Surprise Me!", use_container_width=True)

if generate_clicked or surprise_clicked:
    if surprise_clicked:
        base_prompt = random.choice(SURPRISE_PROMPTS)
        st.info(f"Surprise prompt selected: **{base_prompt}**")
    else:
        if not prompt_input.strip():
            st.warning("Please enter a prompt first.")
            st.stop()
        base_prompt = prompt_input.strip()

    full_prompt = base_prompt + ART_STYLES[art_style]

    if magic_enhance:
        full_prompt += MAGIC_ENHANCE_SUFFIX

    with st.spinner(f"Generating your {width}×{height} image..."):
        try:
            image_bytes = generate_image(full_prompt, width, height)
        except requests.RequestException as exc:
            if magic_enhance:
                st.warning("Generation failed with Magic Enhance — retrying with a simpler prompt...")
                fallback_prompt = base_prompt + ART_STYLES[art_style]
                try:
                    image_bytes = generate_image(fallback_prompt, width, height)
                    full_prompt = fallback_prompt
                except requests.RequestException as exc2:
                    st.error(f"Failed to generate image: {exc2}")
                    st.stop()
            else:
                st.error(f"Failed to generate image: {exc}")
                st.stop()

    style_slug = art_style.lower().replace(" ", "_")
    file_name = f"{style_slug}_image.png"

    st.session_state.last_image = image_bytes
    st.session_state.last_file_name = file_name
    st.session_state.last_prompt = full_prompt

    save_image_bytes(image_bytes, Path("generated_images") / file_name)

    st.success("Image generated successfully! ✅")

if st.session_state.last_image:
    st.image(st.session_state.last_image, caption=st.session_state.last_prompt, use_container_width=True)

    st.download_button(
        label="⬇️ Download image",
        data=st.session_state.last_image,
        file_name=st.session_state.last_file_name,
        mime="image/png",
        use_container_width=True,
    )

    with st.expander("Show full prompt sent to the model"):
        st.code(st.session_state.last_prompt, language=None)
else:
    st.info("Enter a prompt and click **Generate Image**, or hit **Surprise Me!** for instant inspiration.")
