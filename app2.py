# # import streamlit as st

# # # -------- Models & Pipelines --------
# # from models.vision_model import RoomVisionModel
# # from models.llm_reasoner import InteriorLLM
# # from pipelines.room_analysis import extract_room_features
# # from pipelines.prompt_compressor import PromptCompressor
# # from pipelines.prompt_generator import generate_image_prompt
# # from diffusion.controlnet_generator import generate_image_controlnet

# # # -------- Streamlit Page Config --------
# # st.set_page_config(
# #     page_title="AI Interior Designer",
# #     layout="wide"
# # )

# # st.title("🏠 AI Interior Designer – Room to Furnished Design")

# # # -------- Image Upload --------
# # uploaded = st.file_uploader(
# #     "Upload an empty or partially furnished room image",
# #     type=["jpg", "png", "jpeg"]
# # )

# # if uploaded:
# #     # Save image locally
# #     with open("temp.jpg", "wb") as f:
# #         f.write(uploaded.read())

# #     st.image(
# #         "temp.jpg",
# #         caption="Original Room Image",
# #         use_column_width=True
# #     )

# #     # -------- Initialize Models --------
# #     vision_model = RoomVisionModel()
# #     llm = InteriorLLM()
# #     compressor = PromptCompressor()

# #     # -------- Room Analysis --------
# #     with st.spinner("🔍 Analyzing room structure..."):
# #         caption = vision_model.analyze("temp.jpg")
# #         room = extract_room_features(caption)

# #     st.subheader("🧩 Room Analysis")
# #     st.json(room)

# #     # -------- Interior Design Reasoning --------
# #     with st.spinner("🛋 Creating interior design plan..."):
# #         design_text = llm.generate(room)

# #     st.subheader("🛋 Interior Design Recommendation")
# #     if not design_text:
# #         st.error("Interior design generation failed.")
# #         st.stop()
# #     else:
# #         st.markdown(design_text)

# #     # -------- Prompt Compression --------
# #     with st.spinner("🧠 Compressing design into visual prompt..."):
# #         compressed_prompt = compressor.compress(design_text, room)

# #     st.subheader("🧠 Compressed Visual Prompt (CLIP-safe)")
# #     st.code(compressed_prompt)

# #     # -------- Final Diffusion Prompt --------
# #     positive_prompt, negative_prompt = generate_image_prompt(
# #         room,
# #         compressed_prompt
# #     )

# #     st.subheader("🎨 Final Image Generation Prompt")
# #     st.code(positive_prompt)

# #     # -------- ControlNet Image Generation --------
# #     st.subheader("🖼 Generated Interior Design (ControlNet – Layout Preserved)")

# #     if st.button("Generate Image with ControlNet"):
# #         with st.spinner("⚙️ Generating image (this may take a few minutes on CPU)..."):
# #             generated_image, edge_map = generate_image_controlnet(
# #                 image_path="temp.jpg",
# #                 prompt=positive_prompt,
# #                 negative_prompt=negative_prompt
# #             )

# #         col1, col2 = st.columns(2)

# #         with col1:
# #             st.image(
# #                 edge_map,
# #                 caption="Canny Edge Map (Structure Guidance)",
# #                 use_column_width=True
# #             )

# #         with col2:
# #             st.image(
# #                 generated_image,
# #                 caption="AI Generated Furnished Interior",
# #                 use_column_width=True
# #             )

# #         st.success("✅ Interior design generated with layout preservation!")
# #         st.balloons()


# import streamlit as st

# # -------- Models & Pipelines --------
# from models.vision_model import RoomVisionModel
# from models.llm_reasoner import InteriorLLM
# from pipelines.room_analysis import extract_room_features
# from pipelines.prompt_compressor import PromptCompressor
# from pipelines.prompt_generator import generate_image_prompt
# from diffusion.controlnet_generator import generate_image_controlnet

# # -------- Streamlit Page Config --------
# st.set_page_config(
#     page_title="AI Interior Designer",
#     layout="wide"
# )

# st.title("🏠 AI Interior Designer – Camera-Preserved Redesign")

# # -------- Image Upload --------
# uploaded = st.file_uploader(
#     "Upload an empty or partially furnished room image",
#     type=["jpg", "png", "jpeg"]
# )

# if uploaded:
#     # Save image
#     with open("temp.jpg", "wb") as f:
#         f.write(uploaded.read())

#     st.image(
#         "temp.jpg",
#         caption="Original Room Image",
#         use_column_width=True
#     )

#     # -------- Redesign Mode --------
#     redesign_choice = st.radio(
#         "Redesign Mode",
#         [
#             "Enhance existing (keep layout & furniture similar)",
#             "Complete redesign (replace everything)"
#         ],
#         index=1
#     )

#     redesign_mode = "high" if "Complete" in redesign_choice else "low"

#     # -------- Initialize Models --------
#     vision_model = RoomVisionModel()
#     llm = InteriorLLM()
#     compressor = PromptCompressor()

#     # -------- Room Analysis --------
#     with st.spinner("🔍 Analyzing room structure..."):
#         caption = vision_model.analyze("temp.jpg")
#         room = extract_room_features(caption)

#     st.subheader("🧩 Room Analysis")
#     st.json(room)

#     # -------- Interior Design Reasoning --------
#     with st.spinner("🛋 Designing interior concept..."):
#         design_text = llm.generate(room, redesign_mode=redesign_mode)

#     st.subheader("🛋 Interior Design Recommendation")
#     if not design_text:
#         st.error("Interior design generation failed.")
#         st.stop()
#     else:
#         st.markdown(design_text)

#     # -------- Prompt Compression --------
#     with st.spinner("🧠 Compressing design for image generation..."):
#         compressed_prompt = compressor.compress(design_text, room)

#     st.subheader("🧠 Compressed Visual Prompt (CLIP-safe)")
#     st.code(compressed_prompt)

#     # -------- Final Diffusion Prompt --------
#     positive_prompt, negative_prompt = generate_image_prompt(
#         room=room,
#         compressed_prompt=compressed_prompt,
#         redesign_mode=redesign_mode
#     )

#     st.subheader("🎨 Final Image Generation Prompt")
#     st.code(positive_prompt)

#     # -------- ControlNet Image Generation --------
#     st.subheader("🖼 Generated Interior Design (Camera Angle Preserved)")

#     if st.button("Generate Image"):
#         with st.spinner("⚙️ Generating image (CPU may take a few minutes)..."):
#             generated_image, edge_map = generate_image_controlnet(
#                 image_path="temp.jpg",
#                 prompt=positive_prompt,
#                 negative_prompt=negative_prompt
#             )

#         col1, col2 = st.columns(2)

#         with col1:
#             st.image(
#                 edge_map,
#                 caption="Structure Guidance (Canny Edge Map)",
#                 use_column_width=True
#             )

#         with col2:
#             st.image(
#                 generated_image,
#                 caption="AI Redesigned Interior",
#                 use_column_width=True
#             )

#         st.success("✅ Interior redesign complete!")
#         st.balloons()
import streamlit as st
from models.vision_model import RoomVisionModel
from models.llm_reasoner import InteriorLLM
from pipelines.room_analysis import extract_room_features
from pipelines.prompt_compressor import PromptCompressor
from pipelines.prompt_generator import generate_image_prompt
from diffusion.controlnet_generator import generate_image_controlnet

st.set_page_config(page_title="AI Interior Designer", layout="wide")
st.title("🏠 AI Interior Designer – Camera-Preserved Redesign")

uploaded = st.file_uploader("Upload room image", type=["jpg", "png", "jpeg"])

if uploaded:
    with open("temp.jpg", "wb") as f:
        f.write(uploaded.read())

    st.image("temp.jpg", caption="Original Image", use_column_width=True)

    redesign_choice = st.radio(
        "Redesign Mode",
        [
            "Enhance existing (keep layout & furniture similar)",
            "Complete redesign (replace everything)"
        ],
        index=1
    )

    redesign_mode = "high" if "Complete" in redesign_choice else "low"

    vision = RoomVisionModel()
    llm = InteriorLLM()
    compressor = PromptCompressor()

    with st.spinner("Analyzing room..."):
        caption = vision.analyze("temp.jpg")
        room = extract_room_features(caption)

    st.subheader("🧩 Room Analysis")
    st.json(room)

    with st.spinner("Designing interior..."):
        design = llm.generate(room, redesign_mode=redesign_mode)

    st.subheader("🛋 Interior Design Recommendation")
    st.markdown(design)

    compressed_prompt = compressor.compress(design, room)

    st.subheader("🧠 Compressed Visual Prompt")
    st.code(compressed_prompt)

    positive_prompt, negative_prompt = generate_image_prompt(
        room, compressed_prompt, redesign_mode
    )

    st.subheader("🎨 Final Prompt")
    st.code(positive_prompt)

    if st.button("Generate Image"):
        with st.spinner("Generating (CPU ~3–5 min)..."):
            image, edges = generate_image_controlnet(
                "temp.jpg", positive_prompt, negative_prompt
            )

        col1, col2 = st.columns(2)
        with col1:
            st.image(edges, caption="Canny Edge (Structure)")
        with col2:
            st.image(image, caption="Redesigned Interior")

        st.success("Done ✅")
