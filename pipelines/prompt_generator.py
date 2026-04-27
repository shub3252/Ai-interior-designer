# # # def generate_image_prompt(room, design):
# # #     return f"""
# # # Photorealistic {room['room_type']} interior design,
# # # {room['floor']} floor, {room['walls']} walls,
# # # natural lighting with realistic shadows,
# # # modern minimal interior style,
# # # realistic furniture proportions,
# # # practical and livable layout,
# # # ultra-high quality interior photography,
# # # 8k, sharp focus
# # # """

# # def generate_image_prompt(room, design_text):
# #     """
# #     Dynamic, design-driven prompt generator.
# #     Layout is guided by LLM reasoning, not fixed rules.
# #     """

# #     prompt = f"""
# # Photorealistic furnished {room.get("room_type", "bedroom")} interior design,
# # based on the original room image.

# # Preserve:
# # - Original room dimensions and proportions
# # - Window positions and natural lighting direction
# # - Realistic camera angle similar to the input image

# # Room context:
# # - Room size: {room.get("size", "medium")}
# # - Floor type: {room.get("floor", "original floor material")}
# # - Wall color: {room.get("walls", "light neutral")}
# # - Lighting condition: {room.get("lighting", "natural")}

# # Interior design concept (PRIMARY GUIDANCE):
# # {design_text}

# # Layout behavior (dynamic rules):
# # - Furniture placement should feel natural, space-efficient, and balanced
# # - Avoid rigid symmetry unless it improves usability
# # - Furniture arrangement adapts to room size and window placement
# # - Maintain comfortable walking space and practical usability

# # Style & realism constraints:
# # - Modern, realistic interior design
# # - No fantasy, no artistic exaggeration
# # - Real-world furniture proportions
# # - Livable, functional space

# # Visual quality:
# # - Natural daylight with realistic shadows
# # - High-resolution interior photography
# # - Sharp focus, realistic materials and textures
# # """

# #     return prompt.strip()

# def generate_image_prompt(room, compressed_prompt):
#     """
#     Builds final Stable Diffusion prompt
#     using compressed LLM output.
#     """

#     positive_prompt = f"""
# Photorealistic {room['room_type']} interior,
# {compressed_prompt},
# natural lighting, realistic shadows,
# real-world furniture proportions,
# high-quality interior photography
# """

#     negative_prompt = """
# cartoon, CGI, fantasy, distorted furniture,
# unrealistic colors, green walls,
# empty room, studio lighting, low quality
# """

#     return positive_prompt.strip(), negative_prompt.strip()
# def generate_image_prompt(room, compressed_prompt):
#     positive_prompt = (
#         f"photorealistic {room['room_type']} interior, "
#         f"{compressed_prompt}, "
#         "natural daylight, realistic shadows, "
#         "real-world furniture proportions, "
#         "high-quality interior photography"
#     )

#     negative_prompt = (
#         "cartoon, cgi, fantasy, dark walls, green walls, "
#         "studio lighting, distorted furniture, unreal colors"
#     )

#     return positive_prompt, negative_prompt

# def generate_image_prompt(room, compressed_prompt, redesign_mode="high"):
#     if redesign_mode == "high":
#         redesign_block = (
#             "Preserve camera angle, room geometry, walls, windows, and doors. "
#             "Remove all existing furniture, cabinetry, and decor. "
#             "Redesign the interior completely with a new layout, premium furniture, "
#             "rich materials, layered lighting, and a visually striking design."
#         )
#     else:
#         redesign_block = (
#             "Preserve existing furniture layout and object positions. "
#             "Enhance materials, colors, lighting, and decor while keeping the overall arrangement similar."
#         )

#     positive_prompt = (
#         f"photorealistic {room['room_type']} interior redesign, "
#         f"{redesign_block} "
#         f"{compressed_prompt}, "
#         "high-end interior photography, realistic lighting and shadows, "
#         "luxurious materials, visually rich, non-minimal design"
#     )

#     negative_prompt = (
#         "cartoon, cgi, fantasy, empty room, studio lighting, "
#         "distorted furniture, unrealistic colors, low quality"
#     )

#     return positive_prompt, negative_prompt

def generate_image_prompt(room, compressed_prompt, redesign_mode="high"):
    """
    Builds a ControlNet-safe prompt with camera preservation
    and redesign intensity control.
    """

    if redesign_mode == "high":
        redesign_block = (
            "Preserve camera angle, perspective, room geometry, walls, windows, and doors. "
            "Completely redesign the interior. Replace all furniture, cabinetry, colors, "
            "materials, and lighting. Create a bold, visually rich, premium interior."
        )
    else:
        redesign_block = (
            "Preserve camera angle, perspective, and existing furniture layout. "
            "Enhance materials, colors, lighting, textures, and decor while keeping the layout similar."
        )

    positive_prompt = (
        f"photorealistic {room['room_type']} interior, "
        f"{redesign_block} "
        f"{compressed_prompt}, "
        "high-end interior photography, realistic lighting, natural shadows, "
        "realistic materials, ultra-detailed, visually rich"
    )

    negative_prompt = (
        "cartoon, cgi, sketch, anime, fantasy, distorted perspective, "
        "incorrect geometry, unrealistic colors, empty room, low quality"
    )

    return positive_prompt, negative_prompt
