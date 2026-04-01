import random

PHRASES = {
    "idle": [
        "I'm here.",
        "Ready when you are.",
        "What do you need?",
        "Still with you.",
        "Waiting.",
        "Take your time.",
    ],

    "start": [
        "Begin.",
        "Let's begin.",
        "Focus starts now.",
        "Time to focus.",
        "Time to work.",
        "Stay with it.",
        "We begin now.",
    ],

    "phone": [
        "That is not helping.",
        "Stay with your work.",
        "Put your phone away.",
        "Phone down. Pay attention to your work.",
        "Put it down.",
        "You don't need that right now.",
        "Focus. Not that.",
    ],

    "away": [
        "Where did you go?",
        "Return to your work.",
        "Come back.",
        "Stay here.",
        "You stepped away.",
    ],

    "reset": [
        "Pause. Breathe. Reset.",
        "You are drifting.",
        "Focus again.",
        "Focus reset required. Pause, breathe, and hold still.",
        "Start fresh.",
        "Bring it back.",
    ],

    "hold": [
        "Be still.",
        "Hold.",
        "Stay steady.",
        "Hold still and focus."
    ],

    "success": [
        "Good. Continue.",
        "Good.",
        "That is better.",
        "Better.",
        "Stay with it.",
        "Nice work.",
        "That works.",
    ],

    "complete": [
        "You did well.",
        "Finished.",
        "Session complete.",
        "You're done. Good job.",
    ],

    "assistant": [
        "Ask.",
        "Go ahead.",
        "I'm listening.",
        "What do you need?",
        "Alright.",
        "Go on.",
        "Tell me.",
    ],

    "thinking": [
        "Let me think.",
        "One moment.",
        "Alright.",
    ],

    "return": [
        "Back to it.",
        "Continue.",
        "Let's keep going.",
        "Back to work.",
    ],

    "game_start": [
        "Let's play.",
        "Ready.",
        "Focus.",
    ],

    "game_over": [
        "Game over.",
        "That was close.",
        "Try again.",
    ],

    "game_success": [
        "Good.",
        "You got it.",
        "Nice work.",
    ],

    "reaction_wait": [
        "Wait.",
        "Hold.",
        "Not yet.",
    ],

    "reaction_go": [
        "Now.",
        "Go.",
    ],

    "reaction_fail": [
        "Too soon.",
        "Too slow.",
    ]
}


def say(key):
    phrases = PHRASES.get(key, ["..."])
    return random.choice(phrases)