import cv2
import torch
import streamlit as st
import numpy as np
from PIL import Image

from diffusers import (
    StableDiffusionControlNetPipeline,
    ControlNetModel
)
from controlnet_aux import CannyDetector


@st.cache_resource
def load_controlnet_pipeline():
    controlnet = ControlNetModel.from_pretrained(
        "lllyasviel/sd-controlnet-canny",
        torch_dtype=torch.float32
    )

    pipe = StableDiffusionControlNetPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        controlnet=controlnet,
        torch_dtype=torch.float32
    )

    pipe = pipe.to("cpu")
    return pipe


def generate_image_controlnet(
    image_path,
    prompt,
    negative_prompt
):
    # Load original image
    image = Image.open(image_path).convert("RGB")

    # Generate Canny edges
    canny = CannyDetector()
    canny_image = canny(
        np.array(image),
        low_threshold=100,
        high_threshold=200
    )

    canny_image = Image.fromarray(canny_image)

    # Load pipeline
    pipe = load_controlnet_pipeline()

    result = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        image=canny_image,
        num_inference_steps=30,
        guidance_scale=7.5,
        controlnet_conditioning_scale=1.0
    )

    return result.images[0], canny_image
