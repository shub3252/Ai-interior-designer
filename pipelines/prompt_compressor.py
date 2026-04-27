import subprocess
class PromptCompressor:
    def compress(self, design_text, room):
        prompt = f"""
Summarize the interior design description into
a SHORT visual prompt for Stable Diffusion.

Rules:
- MAX 45 tokens
- Only nouns and adjectives
- Comma-separated
- NO explanations, NO quotes, NO filler text
- Focus on furniture, colors, lighting, materials

Room type: {room.get("room_type")}

Design description:
{design_text}

Output ONLY the visual prompt.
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
