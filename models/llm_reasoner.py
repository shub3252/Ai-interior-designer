# import subprocess

# class InteriorLLM:
#     def generate(self, room_features):
#         prompt = f"""
# You are a professional interior designer.

# Room details:
# {room_features}

# Generate:
# - Design style
# - Furniture and placement
# - Color palette
# - Lighting
# - Decor elements

# Keep it realistic and practical.
# """
#         result = subprocess.run(
#             ["ollama", "run", "llama3"],
#             input=prompt,
#             stdout=subprocess.PIPE,
#             stderr=subprocess.PIPE,
#             text=True,
#             encoding="utf-8",
#             errors="ignore"
#         )

#         return result.stdout.strip()

#         # result = subprocess.run(
#         #     ["ollama", "run", "llama3"],
#         #     input=prompt,
#         #     text=True,
#         #     encoding="utf-8",
#         #     errors="ignore"
#         # )

#         # return result.stdout

import subprocess

class InteriorLLM:
    def generate(self, room_features, redesign_mode="high"):
        prompt = f"""
You are a professional interior designer.

Room details:
{room_features}

Redesign intensity: {redesign_mode}

Instructions:
- Focus on VISUAL changes
- Describe furniture, materials, layout changes
- Avoid long explanations
- Be bold if redesign intensity is high

Output format:
Design Style:
Furniture & Layout:
Materials & Colors:
Lighting:
Decor:
"""

        result = subprocess.run(
            ["ollama", "run", "llama3"],
            input=prompt,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        return result.stdout.strip()
