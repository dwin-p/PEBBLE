""""
Ultrasonic Sensor

This script will be the ultrasonic sensor to detect prescence at the desk.
For now, it will measure if someones hands are on the desk or not.
If they are, it will turn on a relat that will turn on a light.
If they are not, it will turn off the relay and light.

This is a simple implementation that will be expanded upon in the future.
"""

from time import sleep
from gpiozero import DistanceSensor, OutputDevice
from collections import deque
import statistics

# PINS 
TRIG_PIN = 23   # BCM pin for TRIG
ECHO_PIN = 24   # BCM pin for ECHO
RELAY_PIN = 18               # BCM pin number


THRESHOLD_DISTANCE_FT = 1.5  # feet, adjust as needed

RELAY_ACTIVE_HIGH = False    # False = active-low relay (most common)

INTERVAL_SEC = 1.0
METERS_TO_FEET = 3.28084

sensor = None
relay = None
buffer = deque(maxlen=5)  # Buffer for smoothing distance readings

# -----------------------
# Normal project functions
# -----------------------

def setup_ultrasonic():
    global sensor
    if sensor is None:
        sensor = DistanceSensor(trigger=TRIG_PIN, echo=ECHO_PIN)

def read_distance_ft():
    if sensor is None:
        setup_ultrasonic()
    dist = sensor.distance * METERS_TO_FEET
    buffer.append(dist)
    return statistics.mean(buffer)

def is_present():
    return read_distance_ft() < THRESHOLD_DISTANCE_FT
    

 # -----------------------
# Debug-only section
# -----------------------

def setup_relay():
    global relay
    relay = OutputDevice(RELAY_PIN, active_high=False)

def debug_loop():
    setup_ultrasonic()
    setup_relay()

    print("Debug mode: Ultrasonic controlling relay")

    last_state = None

    while True:
        presence = is_present()

        if presence != last_state:
            if presence:
                relay.on()
                print("Present")
            else:
                relay.off()
                print("Not present")

            last_state = presence

        sleep(0.5)


if __name__ == "__main__":
    try:
        debug_loop()
    except KeyboardInterrupt:
        print("Exiting debug mode.")
