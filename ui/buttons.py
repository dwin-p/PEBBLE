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
BTN_DECREASE_PIN = 27
BTN_START_PIN = 22

# Create button objects
btn_increase = Button(BTN_INCREASE_PIN, pull_up=True)
btn_decrease = Button(BTN_DECREASE_PIN, pull_up=True)
btn_start = Button(BTN_START_PIN, pull_up=True)
btn_start.hold_time = 2  # Hold for 2 seconds to trigger hold event

# Simple debounce tracking
_last_press_time = 0
DEBOUNCE_SEC = 0.2


def _debounced():
    global _last_press_time
    now = time()
    if now - _last_press_time < DEBOUNCE_SEC:
        return False
    _last_press_time = now
    return True


def increase_pressed():
    if btn_increase.is_pressed and _debounced():
        return True
    return False


def decrease_pressed():
    if btn_decrease.is_pressed and _debounced():
        return True
    return False


def start_pressed():
    if btn_start.is_pressed and _debounced():
        return True
    return False

def start_held():
    if btn_start.is_held and _debounced():
        return True
    return False

def both_held():
    return btn_increase.is_pressed and btn_decrease.is_pressed