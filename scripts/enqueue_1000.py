import sys
from pathlib import Path

# dodaj katalog główny do PYTHONPATH
sys.path.append(str(Path(__file__).resolve().parent.parent))

import asyncio
from pathlib import Path
from app.services.queue_service import enqueue_task

INPUT_DIR = Path("data/input")

async def enqueue_many():
    files = list(INPUT_DIR.glob("*.jpg"))  # wszystkie jpg w folderze
    if not files:
        print("Brak obrazów w data/input. Wstaw kilka jpg przed uruchomieniem.")
        return

    # powtarzamy pliki jeśli jest mniej niż 1000
    tasks_to_add = []
    while len(tasks_to_add) < 1000:
        tasks_to_add.extend(files)
    tasks_to_add = tasks_to_add[:1000]

    for i, file_path in enumerate(tasks_to_add, 1):
        await enqueue_task({"image_name": file_path.name})
        if i % 50 == 0:
            print(f"Zakolejkowano {i} zdjęć...")

    print("✅ Wszystkie 1000 zdjęć zakolejkowane.")


if __name__ == "__main__":
    asyncio.run(enqueue_many())