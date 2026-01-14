import asyncio
import sqlite3
import uuid
from app.services.image_service import load_image, save_image
from app.services.detection_service import detect_persons

DB_FILE = "storage/tasks.db"

# tworzymy tabelę jeśli nie istnieje
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            task_id TEXT PRIMARY KEY,
            image_name TEXT,
            status TEXT,
            result TEXT
        )
    """)
    conn.commit()
    conn.close()

# inicjalizacja DB
init_db()

async def enqueue_task(payload: dict) -> str:
    """
    Dodaje zadanie do bazy i uruchamia worker w tle
    """
    task_id = str(uuid.uuid4())
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO tasks (task_id, image_name, status, result)
        VALUES (?, ?, ?, ?)
    """, (task_id, payload["image_name"], "PENDING", None))
    conn.commit()
    conn.close()

    # uruchomienie worker w tle
    asyncio.create_task(worker(task_id, payload))
    return task_id


async def worker(task_id, payload):
    """
    Worker wykonujący zadanie w tle i aktualizujący bazę
    """
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE tasks SET status=? WHERE task_id=?", ("PROCESSING", task_id))
        conn.commit()

        # przetwarzanie obrazu
        image = load_image(payload["image_name"])
        persons, processed = detect_persons(image, draw_boxes=True)
        save_image(processed, payload["image_name"])

        # zapis wyniku
        cursor.execute(
            "UPDATE tasks SET status=?, result=? WHERE task_id=?",
            ("DONE", str(persons), task_id)
        )
        conn.commit()
    except Exception as e:
        cursor.execute(
            "UPDATE tasks SET status=?, result=? WHERE task_id=?",
            ("ERROR", str(e), task_id)
        )
        conn.commit()
    finally:
        conn.close()


def get_task(task_id: str):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT task_id, image_name, status, result FROM tasks WHERE task_id=?", (task_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            "task_id": row[0],
            "image_name": row[1],
            "status": row[2],
            "result": row[3]
        }
    return None