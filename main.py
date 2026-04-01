# main.py

from collections import deque
from time import sleep, monotonic

from sensors.mpu_sensor import collect_window_seconds, make_features, calibrate_flat
from sensors.ultrasonic import is_present
from models.model_inference import load_model, predict
from core.timer import StudyTimer
import random
from ui.buttons import (
    increase_pressed,
    decrease_pressed,
    start_pressed,
    increase_held,
    decrease_held,
    start_held,
    both_held,
)
from ui.lcd_display import setup_lcd, display
from outputs.outputs import (
    led_green,
    led_yellow,
    led_red,
    set_led_state,
    set_led_state_safe,
    set_ai_state,
    set_ai_state_safe,
    flash_all_leds,
    happy_beep,
    sad_beep,
    alert_beep,
    ready_beep,
    complete_beep,
    melody,
    thinking_sound,
    ping,
    mario_powerup,
    victory,
    sweep,
    idle_bloop,
)
from core.no import secret_melody

from ai.vision import get_vision_state
from ai.voice import init_voice, speak, speaking, wait_until_done
from core.phrases import say

from ai.assistant import init_assistant, ask_question

from games.games import run_reaction_game, run_simon_says

from sensors.dht_sensor import init_dht, read_temp_humidity
from outputs.fan_control import init_fan, update_fan_from_temp


# =====================================================
# STARTUP SEQUENCE
# =====================================================

setup_lcd()
display("PEBBLE", "Initializing...")
set_led_state_safe("away")
melody()
sleep(1)

init_voice()
init_assistant()
init_fan()
init_dht()

model = load_model("model.pkl")
sleep(1)

display("System Ready", "Waiting...")
ready_beep()
sleep(1)


# =====================================================
# WAIT FOR USER PRESENCE
# =====================================================

display("Waiting for", "user...")
set_led_state_safe("away")

while not is_present():
    sleep(0.2)

display("Hello!", "Ready to study")
happy_beep()
calibrate_flat()
sleep(1)


# =====================================================
# INITIALIZE SYSTEM STATE
# =====================================================

state = "away"

timer = StudyTimer()
selected_minutes = 1
study_running = False
completed_announced = False

pred_buffer = deque(maxlen=5)

phone_lock = 0
phone_alerted = False

last_present = True
distraction_counter = 0

motion_state = "distracted"

last_motion_time = 0
MOTION_INTERVAL = 1.0 # seconds

mode = "companion"

last_both = False

last_idle_phrase_time = 0
IDLE_PHRASE_COOLDOWN = 20

last_led_state = None  
last_ai_state = None

last_display = ("", "")

game_options = ["Reaction", "Simon"]
selected_game = 0

music_options = ["Ping", "Mario", "Victory", "Sweep"]
selected_music = 0

last_vision_time = 0
VISION_INTERVAL = 2.0 # seconds
phone = False
attention = "not_engaged"

blink_timer = 0
blink_state = False
BLINK_INTERVAL = 0.5

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_motion_state():
    """
    Collect motion window and return smoothed state.
    """
    acc, gyro = collect_window_seconds()
    features = make_features(acc, gyro)
    label, conf, _ = predict(features)

    pred_buffer.append(label)

    # 3-of-5 smoothing
    if pred_buffer.count("focused") >= 3:
        return "focused"
    else:
        return "distracted"


def shutdown():
    """
    Safe exit behavior.
    """
    timer.pause()
    display("Goodbye!", "See you soon")
    set_led_state_safe("away")
    sad_beep()
    speak("Goodbye.")
    wait_until_done()
    exit()

def run_focus_game(duration=10):
    global motion_state, last_motion_time

    display("Focus Reset", "Hold still...")
    speak(say("hold"))

    success_time = 0
    fail_counter = 0

    while success_time < duration:

        if monotonic() - last_motion_time > MOTION_INTERVAL:
                motion_state = get_motion_state()
                #motion_state = "focused"
                last_motion_time = monotonic()

        if motion_state == "focused":
            success_time += 1
            display(f"Hold... {success_time}/{duration}", "")
            happy_beep()
            # if success_time in [1, 3, 5, 7, 10]:
            #     speak(f"{success_time}")
            fail_counter = 0
        else:
            fail_counter += 1
            if fail_counter >= 4:
                success_time = 0
                display("Too much motion!", "Try again")
                sad_beep()
                speak(say("hold"))

        sleep(1)

    display("Nice!", "Back to study")
    complete_beep()
    speak(say("success"))
    wait_until_done()

# =====================================================
# MAIN LOOP
# =====================================================

while True:

    # -----------------------------------------
    # LONG PRESS TO EXIT (2 seconds)
    # -----------------------------------------
    if start_held():

        if mode == "timer" and study_running:
            # Cancel session
            timer.pause()
            study_running = False
            display("Session Canceled", "Back to menu")
            sad_beep()
            speak("Canceled")
            wait_until_done()
            continue

        else:
            # Full shutdown
            shutdown()


    current_both = both_held()
    both_edge = current_both and not last_both
    last_both = current_both

    if monotonic() - blink_timer > BLINK_INTERVAL:
        blink_timer = monotonic()
        blink_state = not blink_state

    # -------- FAN CONTROL --------
    temp, _ = read_temp_humidity()
    update_fan_from_temp(temp)


    # -----------------------------------------
    # COMPANION MODE (HOME SCREEN)
    # -----------------------------------------
    if mode == "companion":

        display("PEBBLE", "Ready")

        # LED = idle companion
        set_ai_state_safe("idle")
        if "idle" != last_ai_state:
            set_ai_state_safe("idle")
            last_ai_state = "idle"

        # -------- ENTER TIMER --------
        if start_pressed():
            mode = "timer"
            display("Timer Mode", "Set time")
            speak(say("start"))
            wait_until_done()
            continue

        # -------- ENTER ASSISTANT --------
        if both_edge:
            mode = "assistant"
            display("Assistant Mode", "Press start")
            speak(say("assistant"))
            wait_until_done()
            continue

        if monotonic() - last_idle_phrase_time > IDLE_PHRASE_COOLDOWN and not speaking():
            if random.random() < 0.02:
                speak(say("idle"))
                last_idle_phrase_time = monotonic()
            if random.random() < 0.01:
                idle_bloop()

        # -------- ENTER GAMES --------
        if increase_held():
            mode = "game"
            display("Game", game_options[selected_game])
            speak(say("game_start"))
            wait_until_done()
            sleep(0.2)
            continue

        # -------- ENTER MUSIC --------
        if decrease_held():
            mode = "music"
            display("Music", music_options[selected_music])
            speak("Music")
            wait_until_done()
            sleep(0.2)
            continue

        sleep(0.2)
        continue


    # -----------------------------------------
    # ASSISTANT MODE
    # -----------------------------------------

    if mode == "assistant":

        display("Assistant Mode", "Press start")

        if both_edge:
            mode = "companion"
            display("Returning", "home")
            speak(say("return"))
            wait_until_done()
            continue

        if start_pressed():
            display("Listening...", "")
            set_ai_state_safe("listening")
            if "listening" != last_ai_state:
                set_ai_state_safe("listening")
                last_ai_state = "listening"
            
            thinking_sound()
            #speak(say("thinking"))

            ask_question()

            set_ai_state_safe("speaking")
            if "speaking" != last_ai_state:
                set_ai_state_safe("speaking")
                last_ai_state = "speaking"
            wait_until_done()

            set_ai_state_safe("idle")
            if "idle" != last_ai_state:
                set_ai_state_safe("idle")
                last_ai_state = "idle"
            display("Assistant Mode", "Ask or hold exit")
            sleep(0.3)


        sleep(0.2)
        continue

    # -----------------------------------------
    # GAME MODE
    # -----------------------------------------
    if mode == "game":

        display("Game", game_options[selected_game])
        set_ai_state_safe("idle")
        if "idle" != last_ai_state:
            set_ai_state_safe("idle")
            last_ai_state = "idle"

        # exit back home
        if both_edge:
            mode = "companion"
            display("Returning", "home")
            speak(say("return"))
            wait_until_done()
            sleep(0.2)
            continue

        # cycle forward
        if increase_pressed():
            selected_game = (selected_game + 1) % len(game_options)
            display("Game", game_options[selected_game])
            happy_beep()
            sleep(0.2)
            continue

        # cycle backward
        if decrease_pressed():
            selected_game = (selected_game - 1) % len(game_options)
            display("Game", game_options[selected_game])
            happy_beep()
            sleep(0.2)
            continue

        # launch selected game
        if start_pressed():
            if game_options[selected_game] == "Reaction":
                run_reaction_game()
            elif game_options[selected_game] == "Simon":
                run_simon_says()

            display("Game", game_options[selected_game])
            sleep(0.3)
            continue

        sleep(0.2)
        continue

    #-----------------------------------------
    # MUSIC MODE
    #-----------------------------------------
    if mode == "music":

        display("Music", music_options[selected_music])
        set_ai_state_safe("idle")
        if "idle" != last_ai_state:
            set_ai_state_safe("idle")
            last_ai_state = "idle"

        if both_edge:
            mode = "companion"
            display("Returning", "home")
            speak(say("return"))
            wait_until_done()
            continue

        if increase_pressed():
            selected_music = (selected_music + 1) % len(music_options)
            display("Music", music_options[selected_music])
            happy_beep()
            sleep(0.2)
            continue

        if decrease_pressed():
            selected_music = (selected_music - 1) % len(music_options)
            display("Music", music_options[selected_music])
            happy_beep()
            sleep(0.2)
            continue

        if start_pressed():
            if music_options[selected_music] == "Ping":
                ping()
            elif music_options[selected_music] == "Mario":
                mario_powerup()
            elif music_options[selected_music] == "Victory":
                victory()
            elif music_options[selected_music] == "Sweep":
                sweep()

        sleep(0.2)
        continue

    # -----------------------------------------
    # TIMER MODE
    # -----------------------------------------

    # -------- SET UP TIMER --------
    if mode == "timer" and not study_running:

        if both_edge:
            mode = "companion"
            display("Returning", "home")
            speak(say("return"))
            wait_until_done()
            continue

        if increase_pressed():
            selected_minutes += 5
            sleep(0.2)

        if decrease_pressed():
            selected_minutes = max(5, selected_minutes - 5)
            sleep(0.2)

        if selected_minutes == 100 and both_edge:
            sleep(0.5)  # Short delay to prevent accidental trigger
            display("SECRET MODE", "Activated!")
            speak("Secret mode activated")
            secret_melody(start_held)
            flash_all_leds()
            continue
            
        if both_edge and selected_minutes != 100:
            mode = "companion"
            display("Returning", "home")
            speak(say("return"))
            wait_until_done()
            continue

        if start_pressed():
            timer.set_minutes(selected_minutes)
            timer.start()
            study_running = True
            completed_announced = False
            distraction_counter = 0
            display("Session Started!", f"Focus for {selected_minutes} min")
            happy_beep()
            speak(say("start"))
            wait_until_done()

        display(f"Set: {selected_minutes} min",
                "Start to begin")

        sleep(0.2)
        continue


    # -------- TIMER RUNNING --------
    if mode == "timer" and study_running:
        
        if both_edge:
            timer.pause()

            display("Assistant Mode", "Listening...")
            set_ai_state_safe("listening")
            if "listening" != last_ai_state:
                set_ai_state_safe("listening")
                last_ai_state = "listening"
            ask_question()

            set_ai_state_safe("speaking")
            if "speaking" != last_ai_state:
                set_ai_state_safe("speaking")
                last_ai_state = "speaking"
            wait_until_done()

            set_ai_state_safe("idle")
            if "idle" != last_ai_state:
                set_ai_state_safe("idle")
                last_ai_state = "idle"

            display("Resuming", "Session")
            speak(say("return"))
            wait_until_done()

            timer.start()
            continue

        # ---------------- SENSOR + LOGIC ----------------
        # if monotonic() - last_vision_time > VISION_INTERVAL:
        #     phone, attention = get_vision_state()
        #     last_vision_time = monotonic()
        ultra_present = is_present()
        
        present = ultra_present or (attention == "engaged")

        if present and monotonic() - last_motion_time > MOTION_INTERVAL:
                motion_state = get_motion_state()
                #motion_state = "focused"
                last_motion_time = monotonic()

        if not present:
            state = "away"
            allow = False

            if last_present:
                display("Where did", "you go?")
                speak(say("away"))
                sad_beep()
                sleep(1)
            
            distraction_counter = 0

        else:
            # PHONE PRIORITY
            if phone:
                phone_lock = 3

            if phone_lock > 0:
                state = "very_distracted"
                allow = False
                phone_lock -= 1
                display("Phone Detected!", "Stay focused")
                
                if not phone_alerted:
                    alert_beep()
                    speak(say("phone"))
                    phone_alerted = True
            
                continue
            
            if phone_lock == 0:
                phone_alerted = False

            # MOTION + ATTENTION
            if motion_state == "focused" and attention == "engaged":
                state = "focused"
                distraction_counter = 0
            else:
                state = "distracted"
                distraction_counter += 1

            # Only pause after sustained distraction
            allow = distraction_counter < 2

            if distraction_counter == 3:
                display("Focus Reset", "Required!")
                alert_beep()
                speak(say("reset"))
                wait_until_done()

                run_focus_game()
                distraction_counter = 0

        last_present = present

        timer.update(allow_countdown=allow)

        # SESSION COMPLETE
        if timer.is_completed():

            display("Session Done!", "Great Work!")
            set_led_state_safe("complete")

            if not completed_announced:
                complete_beep()
                speak(say("complete"))
                completed_announced = True

            # RESET SYSTEM
            study_running = False
            selected_minutes = 1
            distraction_counter = 0
            completed_announced = False

            mode = "companion"
            display("PEBBLE", "Ready")
            sleep(0.5)
            continue

        # DISPLAY
        display(f"Time: {timer.get_time_str()}",
                state.upper())

        # if state != last_led_state:
        #     set_led_state_safe(state)
        #     last_led_state = state

        if state == "very_distracted":
            if blink_state:
                led_yellow.on()
            else:
                led_yellow.off()

        elif state == "complete":
            if blink_state:
                led_green.on()
            else:
                led_green.off()

        else:
            if state != last_led_state:
                set_led_state_safe(state)
                last_led_state = state

        sleep(0.2)