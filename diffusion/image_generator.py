import torch
from diffusers import StableDiffusionPipeline
import streamlit as st

@st.cache_resource
def load_sd():
    pipe = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float32
    )
    pipe = pipe.to("cpu")
    return pipe

# def generate_image(prompt):
#     pipe = load_sd()
#     image = pipe(
#         prompt,
#         num_inference_steps=25,
#         guidance_scale=7.5
#     ).images[0]
#     return image
def generate_image(prompt, negative_prompt):
    pipe = load_sd()
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=25,
        guidance_scale=7.5
    ).images[0]
    return image
