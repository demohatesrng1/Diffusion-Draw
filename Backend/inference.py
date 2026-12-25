import base64
import io
import sys
from pathlib import Path

import cv2
from PIL import Image

# diffusion.py is in the Diffusion-Model folder
sys.path.append(str(Path(__file__).parent.parent / "Diffusion-Model"))
from diffusion import pipe


def generate_image(sketch, colors, prompt):
    # The model works with RGB, OpenCV works with BGR
    sketch = cv2.resize(sketch, (768, 512), interpolation=cv2.INTER_AREA)
    sketch = Image.fromarray(cv2.cvtColor(sketch, cv2.COLOR_BGR2RGB))

    full_prompt = f"{prompt}, {' and '.join(colors)} colors, detailed illustration"
    print("Prompt:", full_prompt)

    # strength is how much the model can change the sketch
    image = pipe(
        full_prompt,
        image=sketch,
        strength=0.75,
        num_inference_steps=4,
        guidance_scale=0
    ).images[0]

    # Convert to base64 so the frontend can show it
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()
