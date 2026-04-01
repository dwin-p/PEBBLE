from vosk import Model, KaldiRecognizer
import sounddevice as sd
import numpy as np
import json
import requests
import os
import time

# USE EXISTING VOICE SYSTEM
from ai.voice import speak, wait_until_done

from outputs.outputs import ready_beep

# -------- SETTINGS --------
SAMPLE_RATE = 44100
CHANNELS = 1
RECORD_SECONDS = 5

VOSK_MODEL_DIR = "models/vosk-model-small-en-us-0.15"

DUKE_CHAT_URL = "https://litellm.oit.duke.edu/chat/completions"
MODEL = "gpt-5-mini"

vosk_model = None

conversation_history = []
MAX_HISTORY = 10

# -------- INIT --------

def init_assistant():
    global vosk_model
    vosk_model = Model(VOSK_MODEL_DIR)


# -------- AUDIO --------

def record_audio():
    frames = int(SAMPLE_RATE * RECORD_SECONDS)
    audio = sd.rec(frames, samplerate=SAMPLE_RATE, channels=CHANNELS, dtype="float32")
    sd.wait()
    return audio


def float_to_pcm16(audio):
    x = audio.reshape(-1)
    x = np.clip(x, -1.0, 1.0)
    return (x * 32767).astype(np.int16).tobytes()


# -------- STT --------

def transcribe(audio):
    rec = KaldiRecognizer(vosk_model, SAMPLE_RATE)
    pcm = float_to_pcm16(audio)
    rec.AcceptWaveform(pcm)
    result = json.loads(rec.Result())
    return result.get("text", "").strip()


# -------- LLM --------

def ask_llm(prompt):
    global conversation_history

    token = os.getenv("LITELLM_TOKEN", "").strip()
    if not token:
        return "Missing API key."

    headers = {
        "accept": "application/json",
        "Content-Type": "application/json",
        "x-litellm-api-key": token,
    }

    #prompt = f"Explain simply: {prompt}"

    conversation_history.append({"role": "user", "content": prompt})

    # trim history
    conversation_history = conversation_history[-MAX_HISTORY:]


    messages = [
        {
            "role": "system",
            "content": (
                "You are a calm, grounded study companion speaking out loud. "
                "Respond like a person talking, not writing an essay. "
                "Use short, flowing sentences. "
                "Do not give long explanations unless asked. "
                "Avoid listing multiple meanings or options. "
                "Answer directly and naturally, like a quick explanation. "
                "Speak in smooth, connected sentences, like natural conversation. "
                "Avoid breaking ideas into separate short statements. "
                "Keep responses flowing and easy to listen to."
            )
        }
    ] + conversation_history

    payload = {
        "model": MODEL,
        "messages": messages,
    }

    try:
        resp = requests.post(
            DUKE_CHAT_URL,
            headers=headers,
            json=payload,
            timeout=10
        )

        if resp.status_code != 200:
            return "I could not answer that."

        response = resp.json()["choices"][0]["message"]["content"]

        response = response.replace("\n", " ").strip()

        conversation_history.append({"role": "assistant", "content": response})

        return response

    except Exception:
        return "I am having trouble connecting."


# -------- MAIN FUNCTION --------

def ask_question():
    speak("Ask your question.")

    # Wait until speaking finishes
    wait_until_done()

    # Give user time to react
    time.sleep(2) 

    # Give audible cue that recording started
    ready_beep()

    wait_until_done()

    # Small pause after cue
    time.sleep(0.5)

    audio = record_audio()
    text = transcribe(audio)

    if not text:
        speak("I didn't catch that.")
        return

    print("Heard:", text)

    answer = ask_llm(text)

    print("Answer:", answer)

    answer = answer.replace("\n", " ")
    answer = answer.replace("—", ",")
    answer = answer.strip()

    speak(answer)