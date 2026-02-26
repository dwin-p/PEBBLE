# main.py

from collections import deque
from time import sleep

from sensors.mpu_sensor import collect_window_seconds, make_features, calibrate_flat
from sensors.ultrasonic import is_present
from model.model_inference import load_model, predict
from timer import StudyTimer
from ui.buttons import (
    increase_pressed,
    decrease_pressed,
    start_pressed,
    start_held,
    both_held,
)
from ui.lcd_display import setup_lcd, display
from outputs import (
    set_led_state,
    happy_beep,
    sad_beep,
    alert_beep,
    ready_beep,
    complete_beep,
    melody,
)
from no import secret_melody


# =====================================================
# STARTUP SEQUENCE
# =====================================================

setup_lcd()

display("PEBBLE", "Initializing...")
set_led_state("away")
melody()
sleep(1)

display("Loading Model", "Please wait...")
model = load_model("model.pkl")
sleep(1)

display("System Ready", "Waiting...")
ready_beep()
sleep(1)


# =====================================================
# WAIT FOR USER PRESENCE
# =====================================================

display("Waiting for", "user...")
set_led_state("away")

while not is_present():
    sleep(0.2)

display("Hello!", "Ready to study")
happy_beep()
calibrate_flat()
sleep(1)


# =====================================================
# INITIALIZE SYSTEM STATE
# =====================================================

timer = StudyTimer()
selected_minutes = 1
study_running = False
completed_announced = False

pred_buffer = deque(maxlen=5)

last_present = True
away_announced = False
distraction_counter = 0


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_motion_state():
    """
    Collect motion window and return smoothed state.
    """
    acc, gyro = collect_window_seconds()
    features = make_features(acc, gyro)
    label, conf, _ = predict(features)

    pred_buffer.append(label)

    # 3-of-5 smoothing
    if pred_buffer.count("focused") >= 3:
        return "focused"
    else:
        return "distracted"


def shutdown():
    """
    Safe exit behavior.
    """
    timer.pause()
    display("Goodbye!", "See you soon")
    set_led_state("away")
    sad_beep()
    sleep(2)
    exit()


# =====================================================
# MAIN LOOP
# =====================================================

while True:

    # -----------------------------------------
    # LONG PRESS TO EXIT (2 seconds)
    # -----------------------------------------
    if start_held():

        if study_running:
            # Cancel session
            timer.pause()
            study_running = False
            display("Session Canceled", "Back to menu")
            sad_beep()
            sleep(1)
            continue

        else:
            # Full shutdown
            shutdown()

    # -----------------------------------------
    # IDLE MODE (SET TIME)
    # -----------------------------------------
    if not study_running:

        if increase_pressed():
            selected_minutes += 5
            sleep(0.2)

        if decrease_pressed():
            selected_minutes = max(5, selected_minutes - 5)
            sleep(0.2)

        if start_pressed():
            timer.set_minutes(selected_minutes)
            timer.start()
            study_running = True
            completed_announced = False
            distraction_counter = 0
            display("Session Started!", f"Focus for {selected_minutes} min")
            happy_beep()
            sleep(1)

        display(f"Set: {selected_minutes} min",
                "Press Start")

        if selected_minutes == 100 and both_held():
            sleep(0.5)  # Short delay to prevent accidental trigger
            display("SECRET MODE", "Activated!")
            secret_melody(start_held)
            set_led_state("away")

        sleep(0.1)
        continue

    # -----------------------------------------
    # STUDY RUNNING MODE
    # -----------------------------------------

    present = is_present()

    # ----------------- USER LEFT -----------------
    if not present:

        state = "away"
        allow = False

        if last_present:
            display("Where did", "you go?")
            sad_beep()
            sleep(1)
        
        distraction_counter = 0

    # ----------------- USER PRESENT -----------------
    else:

        motion_state = get_motion_state()
        state = motion_state
        allow = (motion_state == "focused")
        # if motion_state == "distracted":
        #     distraction_counter += 1
        # else:
        #     distraction_counter = 0

        allow = distraction_counter < 2

        # Distraction persistence logic
        if state == "distracted":
            distraction_counter += 1
        else:
            distraction_counter = 0

        # Alert only if distracted for multiple windows
        if distraction_counter == 3:
            display("Stay Focused!", "")
            alert_beep()

    last_present = present

    timer.update(allow_countdown=allow)

    # -----------------------------------------
    # SESSION COMPLETE
    # -----------------------------------------

    if timer.is_completed():

        display("Session Done!", "Great Work!")
        set_led_state("complete")

        if not completed_announced:
            complete_beep()
            completed_announced = True

        sleep(0.2)
        continue

    # -----------------------------------------
    # NORMAL RUN DISPLAY
    # -----------------------------------------

    display(f"Time: {timer.get_time_str()}",
            state.upper())

    set_led_state(state)

    sleep(0.1)