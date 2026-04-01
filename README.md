# PEBBLE — Intelligent Study Companion

## Overview

PEBBLE is a motion-aware, interactive desk companion designed to support focused study sessions.

It combines sensor input, machine learning, and real-time feedback to create an environment that encourages attention and discourages distraction. The system acts as both a **study timer** and a **companion interface**, offering multiple modes including assistant, games, and audio interaction.

This project demonstrates a full embedded AI system:
- Sensor fusion (motion, presence, vision, temperature)
- Feature extraction and classification
- Real-time decision making
- Multi-modal feedback (LED, audio, voice, display)

---

## Key Features

### 🧠 Study Timer (Core System)
- Timer only progresses when:
  - User is present at desk
  - Motion is classified as focused
- Pauses automatically on:
  - Distraction
  - Phone usage
  - Leaving the desk

---

### 👁️ Vision Awareness
- Detects:
  - Phone usage (YOLOv8)
  - User presence/attention
- Works alongside ultrasonic sensor for robust presence detection

---

### 🎤 Voice Assistant
- Speech-to-text (Vosk)
- LLM-powered responses (GPT API)
- Text-to-speech (Piper)
- Supports conversational follow-up questions

---

### 🎮 Interactive Modes
Accessible from the home (companion) screen:

- **Assistant Mode** → Ask questions
- **Game Mode**
  - Reaction Game
  - Simon Says
- **Music Mode**
  - Plays tones and melodies using buzzer

---

### 🌡️ Environmental Control
- Temperature sensor (DHT11)
- Fan automatically turns on/off based on temperature
- Hysteresis prevents rapid switching

---

### 🔊 Audio Feedback System
- PWM buzzer generates:
  - Alerts
  - Success tones
  - Game sounds
  - Musical effects

---

### 💡 LED Feedback
- Focused → Green
- Distracted → Yellow
- Away → Red
- AI states:
  - Listening
  - Thinking
  - Speaking

---

### 🧩 Companion Mode (Home Screen)
- Central navigation system
- Idle personality phrases
- Entry point for all modes

---

## Hardware Components

- Raspberry Pi
- MPU6050 (motion sensor)
- Ultrasonic sensor (presence)
- DHT11 (temperature sensor)
- Camera (vision detection)
- USB microphone
- Speaker
- 16×2 I2C LCD
- Push buttons (3)
- LEDs (3)
- Passive buzzer
- Relay (fan control)

---

## System Architecture

### Inputs
- Motion (MPU6050)
- Presence (Ultrasonic + Vision)
- Temperature (DHT11)
- Voice (Microphone)

---

### Processing
- Feature extraction from motion windows
- Decision Tree classification
- Vision inference (YOLOv8)
- State machine (main control loop)

---

### Outputs
- LCD display (status + UI)
- LED indicators (state + AI feedback)
- Buzzer (tones + music)
- Fan (temperature control)
- Voice (TTS responses)

---

## Machine Learning Pipeline

### Feature Extraction
From motion windows:
- Mean acceleration
- Standard deviation
- Range
- Gyroscope statistics
- Spike count

### Model
- Decision Tree (scikit-learn)
- Trained on labeled motion data

### Performance
- Train accuracy: ~0.92
- Test accuracy: ~0.85

---

## Control Logic

To ensure stable behavior:

- Motion smoothing (5-sample buffer)
- Majority voting (3-of-5)
- Distraction threshold before triggering alerts
- Presence overrides motion state
- Fan uses hysteresis (on/off thresholds)

---

## File Structure

PEBBLE/
│
├── main.py
├── README.md
│
├── ai/
│ ├── assistant.py
│ ├── vision.py
│ └── voice.py
│
├── core/
│ ├── timer.py
│ ├── phrases.py
│ └── no.py
│
├── sensors/
│ ├── mpu_sensor.py
│ ├── ultrasonic.py
│ └── dht_sensor.py
│
├── outputs/
│ ├── outputs.py
│ └── fan_control.py
│
├── ui/
│ ├── buttons.py
│ └── lcd_display.py
│
├── games/
│ └── games.py
│
├── models/
│ ├── model_inference.py
│ └── train_focus_model.py
│
├── tests/
│ └── (hardware + module tests)
│
└── assets/
└── diagrams

---

## How To Run

### Run System
```python3 main.py```

### Run tests
```python -m tests.buzzer_test```

```python -m tests.fan_test```

```python -m tests.assistant_test```

### Interaction Controls
Action	Input
Start timer / select	Start button
Navigate options	Increase / Decrease
Enter Assistant	Hold both buttons
Enter Games	Hold Increase
Enter Music	Hold Decrease
Cancel session	Hold Start
Shutdown	Hold Start (not in session)

## Future Improvements
- Servo-based movement / physical interaction
- Expanded conversational memory
- More advanced vision tracking
- Mobile app integration
- Customizable study profiles

## Summary

PEBBLE is not just a timer, it is a multi-modal intelligent companion that combines sensing, AI, and interaction to actively guide user behavior.

It demonstrates a complete embedded system integrating:

- Machine learning
- Real-time control
- Human interaction design