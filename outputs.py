"""
Outputs Interface
This is where any output devices (LEDs, buzzers) are controlled.

Key:

"""
from gpiozero import LED, Buzzer, PWMOutputDevice
from time import sleep

# BCM pin numbers (adjust if needed)
LED_GREEN_PIN = 5
LED_YELLOW_PIN = 6
LED_RED_PIN = 13
BUZZER_PIN = 19

led_green = LED(LED_GREEN_PIN)
led_yellow = LED(LED_YELLOW_PIN)
led_red = LED(LED_RED_PIN)

# buzzer = Buzzer(BUZZER_PIN) # Active buzzer (on/off only)
buzzer = buzzer = PWMOutputDevice(BUZZER_PIN) # Passive buzzer (can do tones)


def set_led_state(state):
    """
    state: 'focused', 'distracted', 'away', 'complete'
    """
    # Turn everything off first
    led_green.off()
    led_yellow.off()
    led_red.off()

    if state == "focused":
        led_green.on()

    elif state == "distracted":
        led_yellow.on()

    elif state == "away":
        led_red.on()

    elif state == "complete":
        led_green.blink(on_time=0.2, off_time=0.2)

def flash_all_leds(times=10, speed=0.1):
    for _ in range(times):
        led_green.on()
        led_yellow.on()
        led_red.on()
        sleep(speed)
        led_green.off()
        led_yellow.off()
        led_red.off()
        sleep(speed)

def flash_cycle():
    led_green.on()
    sleep(0.05)
    led_green.off()

    led_yellow.on()
    sleep(0.05)
    led_yellow.off()

    led_red.on()
    sleep(0.05)
    led_red.off()

#-----------------------------
# Buzzer Patterns
#-----------------------------

# def alert_beep():
#     """
#     Short alert beep
#     """
#     buzzer.beep(on_time=0.1, off_time=0.1, n=2)


# def happy_beep():
#     # Short upbeat double beep
#     buzzer.on()
#     sleep(0.08)
#     buzzer.off()
#     sleep(0.08)
#     buzzer.on()
#     sleep(0.08)
#     buzzer.off()

# def sad_beep():
#     # Slightly longer descending feel (just slower)
#     buzzer.on()
#     sleep(0.3)
#     buzzer.off()

# def alert_beep():
#     # Quick warning triple
#     for _ in range(3):
#         buzzer.on()
#         sleep(0.1)
#         buzzer.off()
#         sleep(0.1)

# def complete_beep():
#     # Celebration style
#     for _ in range(2):
#         buzzer.on()
#         sleep(0.2)
#         buzzer.off()
#         sleep(0.15)

#-----------------------------
# Passive Buzzer Tone Patterns
#-----------------------------

def play_tone(freq, duration):
    buzzer.frequency = freq
    buzzer.value = 0.5   # 50% duty cycle
    sleep(duration)
    buzzer.off()

def happy_beep():
    play_tone(1500, 0.1)
    sleep(0.05)
    play_tone(2000, 0.1)

def sad_beep():
    play_tone(600, 0.3)

def alert_beep():
    play_tone(1200, 0.1)
    sleep(0.05)
    play_tone(1200, 0.1)
    sleep(0.05)
    play_tone(1200, 0.1)

def ready_beep():
    play_tone(1500, 0.15)
    sleep(0.05)
    play_tone(1800, 0.15)
    sleep(0.05)
    play_tone(2200, 0.2)

def complete_beep():
    
    notes = [
        (523, 0.12),  # C5
        (659, 0.12),  # E5
        (784, 0.12),  # G5
        (1046, 0.25), # High C6 (hold)
    ]

    for freq, duration in notes:
        buzzer.frequency = freq
        buzzer.value = 0.5
        sleep(duration)
        buzzer.off()
        sleep(0.05)

def sweep():
    for freq in range(500, 2500, 100):
        play_tone(freq, 0.02)


def melody():
    notes = [523, 659, 784, 1046]  # C, E, G, High C
    for n in notes:
        play_tone(n, 0.15)
        sleep(0.05)