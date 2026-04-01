""""
Ultrasonic Sensor

This script will be the ultrasonic sensor to detect prescence at the desk.
For now, it will measure if someones is at the desk or not.
"""

from time import sleep
from gpiozero import DistanceSensor, OutputDevice
from collections import deque
import statistics

# PINS 
TRIG_PIN = 23   # BCM pin for TRIG
ECHO_PIN = 24   # BCM pin for ECHO


#THRESHOLD_DISTANCE_FT = 1.5  # feet, adjust as needed
ON_DISTANCE_FT = 1.5  # feet, adjust as needed
OFF_DISTANCE_FT = 2.0  # feet, adjust as needed

#INTERVAL_SEC = 1.0
METERS_TO_FEET = 3.28084

sensor = None
buffer = deque(maxlen=5)  # Buffer for smoothing distance readings

present_state = False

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

    try: 
        dist = sensor.distance * METERS_TO_FEET
        buffer.append(dist)
        if len(buffer) < 3:
            return dist 
        return statistics.mean(buffer)

    except Exception:
        return float('inf')  # If there's an error, treat as no presence

# def is_present():
#     return read_distance_ft() < THRESHOLD_DISTANCE_FT
    
def is_present():
    global present_state
    dist = read_distance_ft()

    if dist < ON_DISTANCE_FT:
        present_state = True
    elif dist > OFF_DISTANCE_FT:
        present_state = False

    return present_state

# -----------------------
# Debug-only section
# -----------------------

def debug_loop():
    setup_ultrasonic()

    print("Debug mode: Ultrasonic")

    last_state = None

    while True:
        presence = is_present()

        if presence != last_state:
            print("Present" if presence else "Not present")
            last_state = presence

        sleep(0.5)


if __name__ == "__main__":
    try:
        debug_loop()
    except KeyboardInterrupt:
        print("Exiting debug mode.")
