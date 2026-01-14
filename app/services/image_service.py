import cv2
from pathlib import Path

INPUT_DIR = Path("data/input")
OUTPUT_DIR = Path("data/output")


def load_image(image_name: str):
    image_path = INPUT_DIR / image_name

    if not image_path.exists():
        raise FileNotFoundError(f"Image {image_name} not found")

    image = cv2.imread(str(image_path))
    return image


def save_image(image, image_name: str):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / image_name
    cv2.imwrite(str(output_path), image)