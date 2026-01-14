from ultralytics import YOLO
import cv2

# Model ładowany raz (bardzo ważne)
model = YOLO("yolov8n.pt")


def detect_persons(image, draw_boxes: bool = False):
    """
    Wykrywa osoby na obrazie.
    Jeśli draw_boxes=True, rysuje bounding boxy.
    """
    results = model(image, conf=0.4)

    persons_count = 0

    for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])
            class_name = model.names[cls_id]

            if class_name == "person":
                persons_count += 1

                if draw_boxes:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(
                        image,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

    return persons_count, image