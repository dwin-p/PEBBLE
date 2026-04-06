from gpiozero import LED
from time import sleep

# Change these to match your pins
# LED_GREEN_PIN = 5
# LED_YELLOW_PIN = 6
# LED_RED_PIN = 13   # Only if you're using one

LED_GREEN_PIN = 17
LED_YELLOW_PIN = 27
LED_RED_PIN = 22   # Only if you're using one


led_green = LED(LED_GREEN_PIN)
led_yellow = LED(LED_YELLOW_PIN)
led_red = LED(LED_RED_PIN)

print("LED test starting... Press Ctrl+C to stop.\n")

try:
    while True:
        print("Green ON")
        led_green.on()
        sleep(1)
        led_green.off()

        print("Yellow ON")
        led_yellow.on()
        sleep(1)
        led_yellow.off()

        print("Red ON")
        led_red.on()
        sleep(1)
        led_red.off()

except KeyboardInterrupt:
    print("\nStopping LED test.")
    led_green.off()
    led_yellow.off()
    led_red.off()