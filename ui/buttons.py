"""
Buttons Interface
Key:
btn_increase: Button to increase the timer duration
btn_decrease: Button to decrease the timer duration
btn_start: Button to start/pause the timer
"""

from gpiozero import Button
from time import time

# BCM pin numbers — change if needed
# BTN_INCREASE_PIN = 17
# BTN_DECREASE_PIN = 22
# BTN_START_PIN = 27

BTN_INCREASE_PIN = 16
BTN_START_PIN = 20
BTN_DECREASE_PIN = 21



# Create button objects
btn_increase = Button(BTN_INCREASE_PIN, pull_up=True)
btn_decrease = Button(BTN_DECREASE_PIN, pull_up=True)
btn_start = Button(BTN_START_PIN, pull_up=True)

# # OLD LOGIC
# btn_start.hold_time = 1.2  # Hold for 1.2 seconds to trigger hold event
# btn_increase.hold_time = 1.2
# btn_decrease.hold_time = 1.2

HOLD_THRESHOLD = 0.6 # seconds

_press_start = {
    "increase": None,
    "decrease": None,
    "start": None,
}

_last_time = {
    "increase": 0,
    "decrease": 0,
    "start": 0,
}

_last_event = {
    "increase": None,
    "decrease": None,
    "start": None,
}
DEBOUNCE_SEC = 0.2

# Simple debounce tracking

def _debounced(key):
    now = time()
    if now - _last_time[key] < DEBOUNCE_SEC:
        return False
    _last_time[key] = now
    return True

def _check_button(btn, key):
    now = time()

    # Button pressed → start timing
    if btn.is_pressed:
        if _press_start[key] is None:
            _press_start[key] = now
        return None

    # Button released → evaluate
    if _press_start[key] is not None:
        duration = now - _press_start[key]
        _press_start[key] = None

        event = "held" if duration >= HOLD_THRESHOLD else "pressed"
        
        if _debounced(key):
            return event

    return None


def start_pressed():
    result = _check_button(btn_start, "start")
    return result == "pressed"

def start_held():
    result = _check_button(btn_start, "start")
    return result == "held"


def increase_pressed():
    result = _check_button(btn_increase, "increase")
    return result == "pressed"

def increase_held():
    result = _check_button(btn_increase, "increase")
    return result == "held"


def decrease_pressed():
    result = _check_button(btn_decrease, "decrease")
    return result == "pressed"

def decrease_held():
    result = _check_button(btn_decrease, "decrease")
    return result == "held"


def both_held():
    if btn_increase.is_pressed and btn_decrease.is_pressed:
        if btn_increase.is_pressed and btn_decrease.is_pressed:
            if (_press_start["increase"] and _press_start["decrease"]):
                if (time() - _press_start["increase"] > HOLD_THRESHOLD and
                    time() - _press_start["decrease"] > HOLD_THRESHOLD):
                    return True
    return False



# #OLD LOGIC
# def increase_pressed():
#     if btn_increase.is_pressed and not btn_increase.is_held and _debounced("increase"):
#         return True
#     return False

# def increase_held():
#     if btn_increase.is_held and _debounced("increase"):
#         return True
#     return False


# def decrease_pressed():
#     if btn_decrease.is_pressed and not btn_decrease.is_held and _debounced("decrease"):
#         return True
#     return False

# def decrease_held():
#     if btn_decrease.is_held and _debounced("decrease"):
#         return True
#     return False


# def start_pressed():
#     if btn_start.is_pressed and not btn_start.is_held and _debounced("start"):
#         return True
#     return False

# def start_held():
#     if btn_start.is_held and _debounced("start"):
#         return True
#     return False


# def both_held():
#     return btn_increase.is_held and btn_decrease.is_held