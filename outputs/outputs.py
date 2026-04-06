"""
Outputs Interface
This is where any output devices (LEDs, buzzers) are controlled.

Key:

"""
from gpiozero import LED, Buzzer, PWMOutputDevice
from time import sleep

# BCM pin numbers (adjust if needed)
# LED_GREEN_PIN = 5
# LED_YELLOW_PIN = 6
# LED_RED_PIN = 13
BUZZER_PIN = 19

LED_GREEN_PIN = 17
LED_YELLOW_PIN = 27
LED_RED_PIN = 22

led_green = LED(LED_GREEN_PIN)
led_yellow = LED(LED_YELLOW_PIN)
led_red = LED(LED_RED_PIN)

# buzzer = Buzzer(BUZZER_PIN) # Active buzzer (on/off only)
buzzer = PWMOutputDevice(BUZZER_PIN) # Passive buzzer (can do tones)


def set_led_state(state):
    """
    state: 'focused', 'distracted', 'away', 'complete'
    """
    # Turn everything off first
    led_green.off()
    led_yellow.off()
    led_red.off()

    # ALSO stop blinking
    # led_green.blink(on_time=0, off_time=0)
    # led_yellow.blink(on_time=0, off_time=0)
    # led_red.blink(on_time=0, off_time=0)

    if state == "focused":
        led_green.on()

    elif state == "distracted":
        led_yellow.on()

    elif state == "very_distracted":
        #led_yellow.blink(on_time=0.2, off_time=0.2)
        led_yellow.on()

    elif state == "away":
        led_red.on()

    elif state == "complete":
        #led_green.blink(on_time=0.2, off_time=0.2)
        led_green.on()

last_led_state = None

def set_led_state_safe(state):
    global last_led_state

    if state == last_led_state:
        return

    last_led_state = state
    set_led_state(state)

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

def set_ai_state(state):
    led_green.off()
    led_yellow.off()
    led_red.off()

    # led_green.blink(on_time=0, off_time=0)
    # led_yellow.blink(on_time=0, off_time=0)
    # led_red.blink(on_time=0, off_time=0)

    if state == "idle":
        led_yellow.on()

    elif state == "listening":
        #led_yellow.blink(on_time=0.2, off_time=0.2)
        led_yellow.on()

    elif state == "thinking":
        #led_red.blink(on_time=0.5, off_time=0.5)
        led_red.on()

    elif state == "speaking":
        led_green.on()

last_ai_state = None

def set_ai_state_safe(state):
    global last_ai_state

    if state == last_ai_state:
        return

    last_ai_state = state
    set_ai_state(state)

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
    #buzzer.off()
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

def mario_coin():
    notes = [
        (1319, 0.08),  # E6
        (1568, 0.12),  # G6
    ]
    for f, d in notes:
        play_tone(f, d)

def mario_powerup():
    notes = [523, 659, 784, 1046]
    for f in notes:
        play_tone(f, 0.08)
        sleep(0.02)

def error_sound():
    play_tone(400, 0.2)
    sleep(0.05)
    play_tone(300, 0.3)

def ping():
    play_tone(1000, 0.05)
    sleep(0.02)
    play_tone(1500, 0.1)

def startup_chime():
    notes = [523, 659, 784]
    for f in notes:
        play_tone(f, 0.1)
        sleep(0.03)

def level_up():
    notes = [784, 988, 1319]
    for f in notes:
        play_tone(f, 0.08)
        sleep(0.03)

def thinking_sound():
    for f in range(600, 900, 40):
        play_tone(f, 0.02)

def idle_bloop():
    play_tone(700, 0.05)

def victory():
    notes = [523, 659, 784, 1046, 784]
    for f in notes:
        play_tone(f, 0.12)
        sleep(0.04)

def melody2():
    # More complex melody (Twinkle Twinkle Little Star)
    notes = [
        (523, 0.3),  # C
        (523, 0.3),  # C
        (784, 0.3),  # G
        (784, 0.3),  # G
        (880, 0.3),  # A
        (880, 0.3),  # A
        (784, 0.6),  # G (hold)
    ]

    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody3():
    # Another melody (Ode to Joy)
    notes = [
        (523, 0.3),  # C
        (523, 0.3),  # C
        (587, 0.3),  # D
        (659, 0.3),  # E
        (659, 0.3),  # E
        (587, 0.3),  # D
        (523, 0.6),  # C (hold)
    ]

    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody4():
    # Yet another melody (Mario Jump)
    notes = [
        (659, 0.1),  # E
        (784, 0.1),  # G
        (1046, 0.2), # C6
    ]
    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody5():
    # And another (Star Wars Imperial March)
    notes = [
        (523, 0.3),  # C
        (523, 0.3),  # C
        (523, 0.3),  # C
        (415, 0.2),  # F
        (587, 0.5),  # D
    ]
    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def melody6():
    # Final melody (Super Mario Power-Up)
    notes = [
        (1046, 0.1), # C6
        (1318, 0.1), # E6
        (1567, 0.1), # G6
        (2093, 0.2), # C7
    ]
    for freq, duration in notes:
        play_tone(freq, duration)
        sleep(0.05)

def boss_mode():
    # Chaotic 8-bit boss battle riff
    riff = [
        (988, 0.08), (1175, 0.08), (1318, 0.08), (1175, 0.08),
        (988, 0.08), (1175, 0.08), (1318, 0.08), (1568, 0.12),
        (1318, 0.08), (1175, 0.08), (988, 0.12),
        (784, 0.08), (988, 0.08), (1175, 0.08), (1318, 0.15),
    ]

    for freq, dur in riff:
        buzzer.frequency = freq
        buzzer.value = 0.5
        sleep(dur)
        buzzer.off()
        sleep(0.02)

# -----------------------------
# SONG REGISTRY
# -----------------------------

SONGS = {
    "Ping": ping,
    "Mario Powerup": mario_powerup,
    "Victory": victory,
    "Sweep": sweep,
    "Melody": melody,
    "Melody 2": melody2,
    "Melody 3": melody3,
    "Melody 4": melody4,
    "Melody 5": melody5,
    "Melody 6": melody6,
    "Boss Mode": boss_mode,
}