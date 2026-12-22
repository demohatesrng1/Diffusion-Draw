from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImageRequest(BaseModel):
    image: str


@app.get("/")
def home():
    return {
        "message": "diffusion is running"
        }


@app.post("/generate")
async def generate(request: ImageRequest):
    image = request.image

    print("Converting the Received image")

    return{
        "message": "image received",
        "received": True
    }