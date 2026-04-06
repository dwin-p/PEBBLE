import numpy as np
import sounddevice as sd
from piper import PiperVoice
import threading
import queue
from time import sleep
from threading import Lock

VOICE_MODEL = "models/en_GB-alan-medium.onnx"
VOICE_CONFIG = "models/en_GB-alan-medium.onnx.json"

DEVICE_ID = None

piper = None
speech_queue = queue.Queue()
speaking_lock = Lock()
is_speaking = False

def find_output_device(preferred_names=("USB", "Speaker", "Audio")):
    devices = sd.query_devices()

    for i, dev in enumerate(devices):
        if dev['max_output_channels'] > 0:
            name = dev['name']
            for keyword in preferred_names:
                if keyword.lower() in name.lower():
                    print(f"[AUDIO] Using device {i}: {name}")
                    return i

    print("[AUDIO] No preferred device found, using default")
    return None

def init_voice():
    global piper, DEVICE_ID
    piper = PiperVoice.load(model_path=VOICE_MODEL, config_path=VOICE_CONFIG)

    DEVICE_ID = find_output_device()

    threading.Thread(target=_speech_worker, daemon=True).start()


def speak(text):
    speech_queue.put(text)


def _speech_worker():
    global piper

    global is_speaking


    while True:
        text = speech_queue.get()

        if not text or piper is None:
            continue

        # ----------------------------
        # Generate audio (MONO)
        # ----------------------------
        text = text.strip()
        audio_chunks = []
        for chunk in piper.synthesize(text):
            audio_chunks.append(chunk.audio_float_array)

        audio = np.concatenate(audio_chunks)

        # ----------------------------
        # Tone adjustment (slightly deeper)
        # ----------------------------
        audio = audio * 0.9

        # ----------------------------
        # Speed adjustment (DO THIS ON MONO)
        # ----------------------------
        speed = 0.97
        new_len = int(len(audio) / speed)

        old_idx = np.linspace(0, len(audio) - 1, num=len(audio))
        new_idx = np.linspace(0, len(audio) - 1, num=new_len)

        audio = np.interp(new_idx, old_idx, audio)

        # ----------------------------
        # Normalize audio
        # ----------------------------
        # if np.max(np.abs(audio)) > 0:
        #     audio = audio / np.max(np.abs(audio))

        # ----------------------------
        # Resample to 48kHz
        # ----------------------------
        original_sr = piper.config.sample_rate
        target_sr = 48000

        if original_sr != target_sr:
            duration = len(audio) / original_sr
            new_length = int(duration * target_sr)

            old_idx = np.linspace(0, len(audio) - 1, num=len(audio))
            new_idx = np.linspace(0, len(audio) - 1, num=new_length)

            audio = np.interp(new_idx, old_idx, audio)

        # ----------------------------
        # Convert to stereo (LAST STEP)
        # ----------------------------
        audio = np.column_stack((audio, audio))

        # ----------------------------
        # Play audio
        # ----------------------------
        with speaking_lock:
            is_speaking = True
        if DEVICE_ID is not None:
            sd.play(audio, target_sr, device=DEVICE_ID)
        else:
            sd.play(audio, target_sr)
        sd.wait()
        with speaking_lock:
            is_speaking = False

        speech_queue.task_done()

def speaking():
    with speaking_lock:
        return is_speaking

def wait_until_done():
    while is_speaking or not speech_queue.empty():
        sleep(0.05)