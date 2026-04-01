import cv2
from ultralytics import YOLO
from picamzero import Camera
import time

MODEL_PATH = "yolov8n.pt"
CONF_THRESHOLD = 0.25  # lower for debugging

model = YOLO(MODEL_PATH)
cam = Camera()

print("Starting camera test (press 'q' to quit)\n")

try:
    while True:
        frame = cam.capture_array()

        results = model.predict(source=frame, conf=CONF_THRESHOLD, verbose=False)

        annotated = results[0].plot()

        phone_detected = False

        for result in results:
            for box in result.boxes:
                label = result.names[int(box.cls[0])]
                conf = float(box.conf[0])

                print(f"{label} ({conf:.2f})")

                # Draw label text
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                cv2.putText(
                    annotated,
                    f"{label} {conf:.2f}",
                    (int(x1), int(y1) - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

                if label in ["cell phone", "remote"]:
                    print(">>> PHONE-LIKE OBJECT <<<")
                    phone_detected = True

        # Overlay status text
        if phone_detected:
            cv2.rectangle(annotated, (30, 30), (400, 100), (0, 0, 0), -1)
            cv2.putText(
                annotated,
                "PHONE DETECTED",
                (40, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.2,
                (0, 0, 255),
                3
            )

        cv2.imshow("YOLO Camera Test", annotated)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        time.sleep(0.05)

finally:
    try:
        cam.stop()
    except:
        pass
    cv2.destroyAllWindows()