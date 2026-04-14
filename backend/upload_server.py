"""Temporary upload server for CSV dataset"""
from fastapi import FastAPI, File, UploadFile, APIRouter
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware
import os
import shutil
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent
DATA_DIR = ROOT_DIR / 'data'
DATA_DIR.mkdir(exist_ok=True)

app = FastAPI()
api_router = APIRouter(prefix="/api")

@api_router.post("/upload-dataset")
async def upload_dataset(file: UploadFile = File(...)):
    """Upload the immo_data.csv file"""
    try:
        # Save uploaded file
        file_path = DATA_DIR / 'immo_data.csv'
        with open(file_path, 'wb') as f:
            shutil.copyfileobj(file.file, f)
        
        # Get file size
        file_size = os.path.getsize(file_path)
        file_size_mb = file_size / (1024 * 1024)
        
        return {
            "status": "success",
            "message": f"Dataset uploaded successfully: {file_size_mb:.2f} MB",
            "file_path": str(file_path),
            "size_bytes": file_size
        }
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "message": str(e)}
        )

@api_router.get("/upload-status")
async def upload_status():
    """Check if dataset is uploaded"""
    file_path = DATA_DIR / 'immo_data.csv'
    if file_path.exists():
        file_size = os.path.getsize(file_path)
        return {
            "uploaded": True,
            "size_mb": file_size / (1024 * 1024),
            "path": str(file_path)
        }
    return {"uploaded": False}

app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
