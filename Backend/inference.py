import base64
import io

import cv2
from PIL import Image

from Diffusion_Model.diffusion import pipe

# What each color means in the drawing
meanings = {
    "green": "a person",
    "blue": "a background",
    "red": "an object",
}


def generate_image(sketch, colors, prompt):
    # The model works with RGB, OpenCV works with BGR
    sketch = cv2.resize(sketch, (768, 512), interpolation=cv2.INTER_AREA)
    sketch = Image.fromarray(cv2.cvtColor(sketch, cv2.COLOR_BGR2RGB))

    parts = [meanings[color] for color in colors]
    full_prompt = f"{prompt}, {' and '.join(parts)}, detailed illustration"
    print("Prompt:", full_prompt)

    # strength is how much the model can change the sketch
    image = pipe(
        full_prompt,
        image=sketch,
        strength=1.0,
        num_inference_steps=4,
        guidance_scale=0
    ).images[0]

    # Convert to base64 so the frontend can show it
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
