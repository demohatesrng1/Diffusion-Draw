from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from Backend.preprocessing import read_image, find_colors, find_lines
from Backend.inference import generate_image

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImageRequest(BaseModel):
    image: str
    prompt: str


@app.get("/")
def home():
    return {
        "message": "diffusion is running"
        }


@app.post("/generate")
async def generate(request: ImageRequest):
    print("Converting the Received image")
    sketch = read_image(request.image)
    colors = find_colors(sketch)

    if not colors:
        return {
            "message": "draw something first"
        }

    print("Generating the image")
    lines = find_lines(sketch)
    image = generate_image(lines, colors, request.prompt)

    return {
        "message": "image generated",
        "colors": colors,
        "image": image
    }
