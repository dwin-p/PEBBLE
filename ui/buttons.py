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
BTN_INCREASE_PIN = 17
BTN_DECREASE_PIN = 22
BTN_START_PIN = 27

# Create button objects
btn_increase = Button(BTN_INCREASE_PIN, pull_up=True)
btn_decrease = Button(BTN_DECREASE_PIN, pull_up=True)
btn_start = Button(BTN_START_PIN, pull_up=True)

btn_start.hold_time = 1.2  # Hold for 1.2 seconds to trigger hold event
btn_increase.hold_time = 1.2
btn_decrease.hold_time = 1.2

# Simple debounce tracking
_last_press_times = {
    "increase": 0,
    "decrease": 0,
    "start": 0,
}
DEBOUNCE_SEC = 0.2

_press_start_times = {
    "increase": 0,
    "decrease": 0,
    "start": 0,
}

PRESS_DELAY = 0.3  # seconds (short delay to detect hold)

## Updated Logic
# def _debounced(key):
#     now = time()
#     if now - _last_press_times[key] < DEBOUNCE_SEC:
#         return False
#     _last_press_times[key] = now
#     return True


# def start_pressed():
#     if btn_start.is_pressed:
#         if _press_start_times["start"] == 0:
#             _press_start_times["start"] = time()

#         # wait before confirming press
#         if time() - _press_start_times["start"] > PRESS_DELAY:
#             if not btn_start.is_held and _debounced("start"):
#                 _press_start_times["start"] = 0
#                 return True
#     else:
#         _press_start_times["start"] = 0

#     return False

# def start_held():
#     if btn_start.is_held and _debounced("start"):
#         _press_start_times["start"] = 0
#         return True
#     return False


# def increase_pressed():
#     if btn_increase.is_pressed:
#         if _press_start_times["increase"] == 0:
#             _press_start_times["increase"] = time()

#         # wait before confirming press
#         if time() - _press_start_times["increase"] > PRESS_DELAY:
#             if not btn_increase.is_held and _debounced("increase"):
#                 _press_start_times["increase"] = 0
#                 return True
#     else:
#         _press_start_times["increase"] = 0

#     return False

# def increase_held():
#     if btn_increase.is_held and _debounced("increase"):
#         _press_start_times["increase"] = 0
#         return True
#     return False


# def decrease_pressed():
#     if btn_decrease.is_pressed:
#         if _press_start_times["decrease"] == 0:
#             _press_start_times["decrease"] = time()

#         # wait before confirming press
#         if time() - _press_start_times["decrease"] > PRESS_DELAY:
#             if not btn_decrease.is_held and _debounced("decrease"):
#                 _press_start_times["decrease"] = 0
#                 return True
#     else:
#         _press_start_times["decrease"] = 0

#     return False

# def decrease_held():
#     if btn_decrease.is_held and _debounced("decrease"):
#         _press_start_times["decrease"] = 0
#         return True
#     return False


# def both_held():
#     if btn_increase.is_pressed and btn_decrease.is_pressed:
#         if btn_increase.is_held and btn_decrease.is_held and _debounced("both"):
#             return True
#     return False

#OLD LOGIC
def increase_pressed():
    if btn_increase.is_pressed and not btn_increase.is_held and _debounced("increase"):
        return True
    return False

def increase_held():
    if btn_increase.is_held and _debounced("increase"):
        return True
    return False


def decrease_pressed():
    if btn_decrease.is_pressed and not btn_decrease.is_held and _debounced("decrease"):
        return True
    return False

def decrease_held():
    if btn_decrease.is_held and _debounced("decrease"):
        return True
    return False


def start_pressed():
    if btn_start.is_pressed and not btn_start.is_held and _debounced("start"):
        return True
    return False

def start_held():
    if btn_start.is_held and _debounced("start"):
        return True
    return False


def both_held():
    return btn_increase.is_held and btn_decrease.is_held