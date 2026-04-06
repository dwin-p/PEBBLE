from gpiozero import PWMOutputDevice
from time import sleep

FAN_PIN = 18  # same pin you're using

fan = PWMOutputDevice(FAN_PIN)

print("Starting PWM fan test...")

try:
    while True:
        print("OFF")
        fan.value = 0.0
        sleep(2)

        print("LOW (30%)")
        fan.value = 0.3
        sleep(3)

        print("MEDIUM (60%)")
        fan.value = 0.6
        sleep(3)

        print("HIGH (100%)")
        fan.value = 1.0
        sleep(3)

except KeyboardInterrupt:
    print("Stopping fan")
    fan.value = 0.0