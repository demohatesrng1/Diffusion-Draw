import torch

from diffusers import (
    StableDiffusionXLImg2ImgPipeline,
    UNet2DConditionModel,
    EulerDiscreteScheduler,
)

from huggingface_hub import hf_hub_download
from safetensors.torch import load_file

# model repositories
base = "stabilityai/stable-diffusion-xl-base-1.0"
repo = "ByteDance/SDXL-Lightning"
ckpt = "sdxl_lightning_4step_unet.safetensors"

# cuda for Nvidia, mps for Mac
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    raise RuntimeError("no gpu is available")

dtype = torch.float16


# Load the UNet architecture
unet_config = UNet2DConditionModel.load_config(
    base, subfolder="unet"
)
unet = UNet2DConditionModel.from_config(unet_config)



#  Download and load weights for the unet
checkpoint_path = hf_hub_download(repo, ckpt)
weights = load_file(checkpoint_path, device="cpu")
unet.load_state_dict(weights)
unet = unet.to(device=device, dtype=dtype)



# SDXL image to image pipeline, it starts from the sketch
pipe = StableDiffusionXLImg2ImgPipeline.from_pretrained(
    base,
    unet=unet,
    torch_dtype=dtype,
    variant="fp16"
).to(device)



# Configure the scheduler
pipe.scheduler = EulerDiscreteScheduler.from_config(
    pipe.scheduler.config,
    timestep_spacing="trailing"
)
