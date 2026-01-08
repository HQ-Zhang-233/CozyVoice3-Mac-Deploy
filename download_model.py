
from huggingface_hub import snapshot_download
import os

# Define local directory
local_dir = 'pretrained_models/Fun-CosyVoice3-0.5B'

# Create directory if not exists
os.makedirs(local_dir, exist_ok=True)

print(f"Downloading Fun-CosyVoice3-0.5B-2512 to {local_dir}...")

# Download model
snapshot_download(
    repo_id='FunAudioLLM/Fun-CosyVoice3-0.5B-2512',
    local_dir=local_dir,
    resume_download=True
)

print("Download complete.")
