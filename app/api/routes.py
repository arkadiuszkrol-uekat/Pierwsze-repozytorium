from fastapi import APIRouter, HTTPException
from app.services.queue_service import enqueue_task, get_task

from fastapi import UploadFile, File
from pathlib import Path
from app.services.image_service import save_image

import httpx

router = APIRouter()

# dodawanie zadania
@router.get("/detect/local")
async def detect_from_local(image_name: str):
    task_id = await enqueue_task({"image_name": image_name})
    return {
        "task_id": task_id,
        "status": "PENDING"
    }

# sprawdzanie statusu zadania
@router.get("/tasks/{task_id}")
def get_task_status(task_id: str):
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

INPUT_DIR = Path("data/input")
INPUT_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/detect/upload")
async def detect_upload(file: UploadFile = File(...)):
    """
    Przesyłanie zdjęcia przez API i tworzenie zadania
    """
    file_path = INPUT_DIR / file.filename
    contents = await file.read()
    file_path.write_bytes(contents)

    task_id = await enqueue_task({"image_name": file.filename})
    return {
        "task_id": task_id,
        "status": "PENDING"
    }

@router.get("/detect/url")
async def detect_from_url(url: str):
    """
    Pobiera obraz z URL i tworzy zadanie do analizy
    """
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            response.raise_for_status()
        # zapis pliku w input
        filename = url.split("/")[-1]
        file_path = INPUT_DIR / filename
        file_path.write_bytes(response.content)

        task_id = await enqueue_task({"image_name": filename})
        return {
            "task_id": task_id,
            "status": "PENDING"
        }

    except Exception as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail=str(e))