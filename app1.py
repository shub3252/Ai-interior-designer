import streamlit as st
from models.vision_model import RoomVisionModel
from models.llm_reasoner import InteriorLLM
from pipelines.room_analysis import extract_room_features
from pipelines.prompt_compressor import PromptCompressor
from pipelines.prompt_generator import generate_image_prompt
from diffusion.image_generator import generate_image

st.set_page_config(page_title="AI Interior Designer", layout="wide")
st.title("🏠 AI Interior Designer")

uploaded = st.file_uploader("Upload room image", type=["jpg", "png"])

if uploaded:
    # Save uploaded image
    with open("temp.jpg", "wb") as f:
        f.write(uploaded.read())

    st.image("temp.jpg", caption="Uploaded Room", use_column_width=True)

    # Initialize models
    vision = RoomVisionModel()
    llm = InteriorLLM()
    compressor = PromptCompressor()

    # -------- Room Analysis --------
    with st.spinner("Analyzing room..."):
        caption = vision.analyze("temp.jpg")
        room = extract_room_features(caption)

    st.subheader("🧩 Room Analysis")
    st.json(room)

    # -------- Interior Design Reasoning --------
    with st.spinner("Designing interior..."):
        design = llm.generate(room)

    st.subheader("🛋 Interior Design Recommendation")
    if design:
        st.markdown(design)
    else:
        st.error("Design generation failed.")
        st.stop()

    # -------- Prompt Compression --------
    with st.spinner("Compressing design into visual prompt..."):
        compressed_prompt = compressor.compress(design, room)

    st.subheader("🧠 Compressed Image Prompt (CLIP-safe)")
    st.code(compressed_prompt)

    # -------- Final Diffusion Prompt --------
    positive_prompt, negative_prompt = generate_image_prompt(
        room, compressed_prompt
    )

    st.subheader("🎨 Final Image Generation Prompt")
    st.code(positive_prompt)

    # -------- Image Generation --------
    st.subheader("🖼 Generated Interior Design")

    if st.button("Generate Image"):
        with st.spinner("Generating image... (CPU may take 2–4 minutes)"):
            image = generate_image(
                positive_prompt,
                negative_prompt
            )
            st.image(
                image,
                caption="AI Generated Interior Design",
                use_column_width=True
            )

        st.balloons()
