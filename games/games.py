import random
from time import sleep, time

from ui.lcd_display import display
from ui.buttons import start_pressed, increase_pressed, decrease_pressed, both_held
from outputs.outputs import (
    set_led_state,
    set_led_state_safe,
    happy_beep,
    sad_beep,
    alert_beep,
    complete_beep,
    flash_all_leds,
    led_green,
    led_yellow,
    led_red,
)
from ai.voice import speak, wait_until_done


def wait_for_start_or_exit():
    """
    Wait until start is pressed or both buttons are held.
    Returns:
        "start" or "exit"
    """
    while True:
        if start_pressed():
            sleep(0.2)
            return "start"
        if both_held():
            sleep(0.3)
            return "exit"
        sleep(0.1)


# =====================================================
# REACTION GAME
# =====================================================

def run_reaction_game():
    display("Reaction Game", "Press Start")
    speak("Reaction game.")
    wait_until_done()

    result = wait_for_start_or_exit()
    if result == "exit":
        display("Exiting", "game")
        return

    # --------------------------
    # START SEQUENCE
    # --------------------------
    display("Get Ready", "")
    flash_all_leds(times=2, speed=0.08)
    speak("Wait.")
    wait_until_done()
    sleep(0.3)

    level = 1

    while True:

        display("Reaction Game", f"Level {level}")
        sleep(0.3)

        # --------------------------
        # RANDOM WAIT + FAKE OUT
        # --------------------------
        wait_time = random.uniform(2.0, 4.0)

        display("Wait...", "")
        set_led_state_safe("away")

        start_time = time()
        fake_out_triggered = False

        while time() - start_time < wait_time:

            # Fake-out chance
            if not fake_out_triggered and random.random() < 0.02:
                fake_out_triggered = True
                display("...NOW?", "")
                alert_beep()
                sleep(0.3)
                display("Wait...", "")
            
            # If user presses too early
            if start_pressed():
                display("Game Over", f"Level {level}")
                sad_beep()
                speak("Too soon.")
                wait_until_done()
                sleep(1.5)

                display("Returning", "to menu")
                sleep(0.5)
                return

            if both_held():
                display("Exiting", "game")
                sleep(0.5)
                return

            sleep(0.1)

        # --------------------------
        # REAL GO SIGNAL
        # --------------------------
        display("NOW!", "Press!")
        set_led_state_safe("focused")
        happy_beep()

        reaction_start = time()
        timeout = max(1.5 - (level * 0.1), 0.5)

        while True:

            if start_pressed():
                reaction = time() - reaction_start

                # --------------------------
                # SCORING
                # --------------------------
                if reaction < 0.2:
                    msg = "Perfect"
                elif reaction < 0.35:
                    msg = "Fast"
                elif reaction < 0.6:
                    msg = "Good"
                else:
                    msg = "Slow"

                display(msg, f"{reaction:.2f}s")
                speak(f"{msg}. {reaction:.2f} seconds.")
                wait_until_done()

                level += 1
                sleep(8)
                break

            if time() - reaction_start > timeout:
                display("Missed!", "")
                sleep(0.3)
                display("Game Over", f"Level {level}")
                sad_beep()
                speak("Too slow.")
                wait_until_done()
                sleep(1.5)

                display("Returning", "to menu")
                sleep(0.5)
                return

            if both_held():
                display("Exiting", "game")
                return

            sleep(0.1)


# =====================================================
# SIMON SAYS
# =====================================================

SIMON_COLORS = ["focused", "distracted", "away"]
SIMON_NAMES = {
    "focused": "Green",
    "distracted": "Yellow",
    "away": "Red",
}


def flash_color(color, duration=0.5):
    set_led_state(color)
    happy_beep()
    sleep(duration)

    # Turn everything off
    # Direct control to avoid "away" red LED
    led_green.off()
    led_yellow.off()
    led_red.off()

    sleep(0.2)


def show_sequence(sequence, flash_delay):
    display("Simon Says", "Watch closely")
    sleep(0.5)

    for color in sequence:
        flash_color(color, flash_delay)


def get_player_input(sequence_length):
    """
    Input mapping:
    - increase button = green
    - start button = yellow
    - decrease button = red

    Returns:
        list of color strings, or None if exited
    """
    user_sequence = []

    display("Your turn", "Up/Start/Down")

    while len(user_sequence) < sequence_length:
        if increase_pressed():
            user_sequence.append("focused")
            display("Input", "Green")
            flash_color("focused", 0.2)
            sleep(0.2)

        elif start_pressed():
            user_sequence.append("distracted")
            display("Input", "Yellow")
            flash_color("distracted", 0.2)
            sleep(0.2)

        elif decrease_pressed():
            user_sequence.append("away")
            display("Input", "Red")
            flash_color("away", 0.2)
            sleep(0.2)

        elif both_held():
            return None

        sleep(0.1)

    return user_sequence


def run_simon_says():
    """
    Simon Says memory game with 3 button inputs:
    - up = green
    - start = yellow
    - down = red
    """
    round_num = 1
    level = 1
    LEVEL_SIZE = 5

    flash_delay = 0.5   # starting speed
    MIN_DELAY = 0.2     # fastest allowed


    display("Simon Says", "Press Start")
    speak("Simon says.")
    wait_until_done()

    result = wait_for_start_or_exit()
    if result == "exit":
        display("Exiting", "game")
        return

    display("Get Ready", "")
    flash_all_leds(times=2, speed=0.1)
    speak("Ready")
    wait_until_done()
    sleep(0.3)

    sequence = []

    while True:
        if round_num > 1 and round_num % LEVEL_SIZE == 1:
            # new level → reset sequence
            sequence = [random.choice(SIMON_COLORS)]

            # speed up
            flash_delay = max(MIN_DELAY, flash_delay * 0.92)

            level += 1
            display("Level Up!", f"Level {level}")
            speak(f"Level {level}")
            wait_until_done()
            sleep(0.3)

            
        else:
            sequence.append(random.choice(SIMON_COLORS))

        display(f"Round {round_num}", f"Level {level}")
        speak(f"Round {round_num}")
        wait_until_done()
        sleep(0.3)

        show_sequence(sequence, flash_delay)

        user_sequence = get_player_input(len(sequence))

        if user_sequence is None:
            display("Exiting", "game")
            set_led_state_safe("away")
            sleep(0.5)
            return

        if user_sequence == sequence:
            display("Correct!", f"Round {round_num}")
            complete_beep()
            speak(random.choice(["Good.", "Nice.", "Correct."]))
            wait_until_done()
            round_num += 1
            sleep(1)
        else:
            display("Game Over", f"Score {round_num - 1}")
            sad_beep()
            speak(f"Game over. Score {round_num - 1}")
            wait_until_done()
            flash_all_leds(times=5, speed=0.1)
            set_led_state_safe("away")
            sleep(2)

            display("Returning", "to menu")
            sleep(0.5)
            return