from gpiozero import Button
from time import sleep

# Change pins if needed
# BTN_INCREASE_PIN = 17
# BTN_DECREASE_PIN = 22
# BTN_START_PIN = 27

BTN_INCREASE_PIN = 16
BTN_START_PIN = 20
BTN_DECREASE_PIN = 21

btn_increase = Button(BTN_INCREASE_PIN, pull_up=True)
btn_decrease = Button(BTN_DECREASE_PIN, pull_up=True)
btn_start = Button(BTN_START_PIN, pull_up=True)

print("Button test started. Press Ctrl+C to exit.\n")

last_inc = False
last_dec = False
last_start = False

try:
    while True:
        inc = btn_increase.is_pressed
        dec = btn_decrease.is_pressed
        start = btn_start.is_pressed

        # Edge detection (only print once per press)
        if inc and not last_inc:
            print("INCREASE button pressed")

        if dec and not last_dec:
            print("DECREASE button pressed")

        if start and not last_start:
            print("START button pressed")

        last_inc = inc
        last_dec = dec
        last_start = start

        sleep(0.05)

except KeyboardInterrupt:
    print("\nButton test stopped.")