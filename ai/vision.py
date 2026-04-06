from ultralytics import YOLO
from picamzero import Camera
import time

MODEL_PATH = "yolov8n.pt"
CONF_THRESHOLD = 0.25

model = None
cam = None

CHECK_INTERVAL = 0.7
last_check_time = 0

phone_detected = False
person_present = False
attention_state = "not_engaged"
phone_counter = 0


def init_vision():
    global model, cam
    model = YOLO(MODEL_PATH)
    cam = Camera()


def get_vision_state():
    global last_check_time, phone_detected, person_present, attention_state, phone_counter

    if model is None or cam is None:
        return False, False, "not_engaged"

    if time.time() - last_check_time < CHECK_INTERVAL:
        return phone_detected, person_present, attention_state

    try:
        frame = cam.capture_array()
    except Exception:
        return phone_detected, person_present, attention_state

    h, w, _ = frame.shape

    results = model.predict(source=frame, conf=CONF_THRESHOLD, verbose=False)

    detected_phone_this_frame = False
    detected_person_this_frame = False
    engaged = False
    # found_both = False
    
    for result in results:
        for box in result.boxes:
            label = result.names[int(box.cls[0])]
            conf = float(box.conf[0])

            # -------- PHONE DETECTION --------
            if label in ["cell phone", "remote"] and conf >= CONF_THRESHOLD:
                detected_phone_this_frame = True

            # -------- ATTENTION DETECTION --------
            if label == "person" and conf >= CONF_THRESHOLD:
                detected_person_this_frame = True
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                center_x = (x1 + x2) / 2

                # Check if centered
                if abs(center_x - w/2) < w * 0.25:
                    engaged = True

                # BREAK EARLY if both found
        #     if detected_phone_this_frame and engaged:
        #         found_both = True
        #         break

        # if found_both:
        #     break

    # -------- TEMPORAL SMOOTHING --------
    if detected_phone_this_frame:
        phone_counter = min(phone_counter + 1, 3)
    else:
        phone_counter = max(0, phone_counter - 1)

    phone_detected = phone_counter >= 2
    person_present = detected_person_this_frame
    attention_state = "engaged" if engaged else "not_engaged"

    last_check_time = time.time()

    return phone_detected, person_present, attention_state