from gpiozero import PWMOutputDevice
from time import sleep

fan = PWMOutputDevice(18)

while True:
    print("ON")
    fan.value = 1.0
    sleep(2)

    print("OFF")
    fan.value = 0.0
    sleep(2)