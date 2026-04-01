# fan_control.py (Relay version)

# Simple fan control using a relay module
from gpiozero import OutputDevice

# -----------------------------
# Configuration
# -----------------------------

RELAY_PIN = 18
RELAY_ACTIVE_HIGH = True   # Most relay modules are active-low

relay = None
fan_state = False


# -----------------------------
# Setup
# -----------------------------

def init_fan():
    global relay

    if relay is not None:
        relay.off()
        relay.close()

    relay = OutputDevice(
        RELAY_PIN,
        active_high=RELAY_ACTIVE_HIGH,
        initial_value=False
    )


# -----------------------------
# Control
# -----------------------------

def fan_on():
    global fan_state
    if relay is None:
        return

    relay.on()
    fan_state = True
    #print("[FAN] ON")


def fan_off():
    global fan_state
    if relay is None:
        return

    relay.off()
    fan_state = False
    #print("[FAN] OFF")


def update_fan_from_temp(temp):
    """
    Simple ON/OFF logic for now
    """
    global fan_state

    if temp is None:
        return

    ON_TEMP = 30  # Adjust threshold as needed
    OFF_TEMP = 28  # Adjust threshold as needed

    # Adjust threshold as needed
    if temp >= ON_TEMP and not fan_state:
        fan_on()
    elif temp < OFF_TEMP and fan_state:
        fan_off()



# #fan_control.py (MOSFET VERSION)

# from gpiozero import PWMOutputDevice

# # -----------------------------
# # Configuration
# # -----------------------------

# FAN_PIN = 18  # GPIO18 (PWM-capable)

# fan = PWMOutputDevice(FAN_PIN)

# current_speed = 0.0


# # -----------------------------
# # Setup
# # -----------------------------

# def init_fan():
#     global fan
#     fan.value = 0.0  # start OFF


# # -----------------------------
# # Control
# # -----------------------------

# def set_fan_speed(value):
#     global current_speed

#     # clamp 0–1
#     value = max(0.0, min(1.0, value))

#     fan.value = value
#     current_speed = value

#     print(f"[FAN] Speed: {value:.2f}")


# def fan_on():
#     set_fan_speed(1.0)


# def fan_off():
#     set_fan_speed(0.0)


# # -----------------------------
# # Temperature → Speed Mapping
# # -----------------------------

# def update_fan_from_temp(temp):
#     """
#     Smooth PWM control based on temperature
#     """

#     if temp is None:
#         return

#     # -------- OPTION 1: STEP CONTROL --------
#     if temp < 28:
#         speed = 0.0
#     elif temp < 32:
#         speed = 0.3
#     elif temp < 36:
#         speed = 0.5
#     elif temp < 40:
#         speed = 0.7
#     else:
#         speed = 1.0

#     set_fan_speed(speed)