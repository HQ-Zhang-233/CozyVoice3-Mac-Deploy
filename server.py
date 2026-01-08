
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
import shutil
import os
import uuid
from cosyvoice_service import CosyVoiceService

app = FastAPI(title="CosyVoice3 API", description="API for Voice Cloning using CosyVoice3")

# Initialize service globally
# We verify model path exists
MODEL_PATH = "pretrained_models/Fun-CosyVoice3-0.5B"
if not os.path.exists(MODEL_PATH):
    print(f"Warning: Model path {MODEL_PATH} does not exist. Please run download_model.py first.")
    service = None
else:
    try:
        service = CosyVoiceService(model_path=MODEL_PATH)
    except Exception as e:
        print(f"Error initializing service: {e}")
        service = None

# Ensure temp and output directories exist
TEMP_DIR = "temp_uploads"
OUTPUT_DIR = "generated_audio"
os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.get("/health")
async def health_check():
    if service is None:
        return {"status": "error", "message": "Service not initialized"}
    return {"status": "ok", "message": "CosyVoice3 service is ready"}

@app.post("/clone")
async def clone_voice(
    text: str = Form(..., description="Text to synthesize"),
    prompt_text: str = Form(..., description="Transcript of the prompt audio"),
    prompt_audio: UploadFile = File(..., description="Reference audio file (wav/mp3)"),
    stream: bool = Form(False, description="Whether to stream the output (not fully supported in this API wrapper yet)")
):
    """
    Clone voice based on a reference audio and text.
    """
    if service is None:
        raise HTTPException(status_code=503, detail="Voice service is not initialized")

    # Save uploaded file
    file_extension = os.path.splitext(prompt_audio.filename)[1]
    if not file_extension:
        file_extension = ".wav" # Default to wav if no extension
        
    request_id = str(uuid.uuid4())
    temp_audio_path = os.path.join(TEMP_DIR, f"{request_id}{file_extension}")
    
    try:
        with open(temp_audio_path, "wb") as buffer:
            shutil.copyfileobj(prompt_audio.file, buffer)
            
        output_filename = f"output_{request_id}.wav"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        
        # Call service
        # Note: clone_voice handles the prompt text instruction wrapping
        generated_path = service.clone_voice(
            text=text,
            prompt_audio_path=temp_audio_path,
            prompt_text=prompt_text,
            output_path=output_path,
            stream=stream # Note: Service might just return path, streaming response needs different handling
        )
        
        # Return file
        return FileResponse(generated_path, media_type="audio/wav", filename=output_filename)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Cleanup temp upload file
        if os.path.exists(temp_audio_path):
            os.remove(temp_audio_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
