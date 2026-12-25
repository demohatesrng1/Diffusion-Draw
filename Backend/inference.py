import base64
import io

from PIL import Image

from Diffusion_Model.diffusion import pipe

# What each color means in the drawing
meanings = {
    "green": "a person",
    "orange": "a house",
    "purple": "a tree",
    "yellow": "a sun",
    "red": "an object",
    "blue": "a background",
}


# Describe the drawing in words, for example "3 people, a house, a tree"
def make_prompt(colors, prompt):
    parts = [prompt] if prompt else []

    for color, meaning in meanings.items():
        if color == "green" and colors.get(color, 0) > 1:
            parts.append(f"{colors[color]} people")
        elif color in colors:
            parts.append(meaning)

    return ", ".join(parts) + ", detailed illustration"


def generate_image(lines, colors, prompt):
    full_prompt = make_prompt(colors, prompt)
    print("Prompt:", full_prompt)

    # adapter_conditioning_scale is how closely the model follows the lines
    image = pipe(
        full_prompt,
        image=Image.fromarray(lines).convert("RGB"),
        width=768,
        height=512,
        adapter_conditioning_scale=0.6,
        num_inference_steps=4,
        guidance_scale=0
    ).images[0]

    # Convert to base64 so the frontend can show it
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
