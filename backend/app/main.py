from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import shutil
import os
from .services.ai_engine import generate_3d_model

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the outputs folder so the frontend can fetch the generated .glb files
os.makedirs("outputs", exist_ok=True)
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")

@app.post("/api/generate-3d")
async def generate_3d(file: UploadFile = File(...)):
    # 1. Save the uploaded 2D image
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # 2. Send to AI Engine
    # For this prototype, we will return a public 3D model URL to test the UI.
    # Once you pick an API (like Meshy or Tripo3D), we will wire it up here.
    model_url = await generate_3d_model(file_location)
    
    return {"status": "success", "model_url": model_url} 
