# PEBBLE — Motion-Aware Study Companion (Midterm Project)

## Overview

PEBBLE is a motion-aware desktop companion designed to reinforce focused study behavior.

The system uses motion sensing and environmental awareness to determine whether a user is actively engaged at their desk. A countdown timer only progresses when the system detects sustained stillness and presence.

This project demonstrates a complete edge AI pipeline:
- Sensor data collection
- Feature extraction
- Model training
- Real-time inference
- Closed-loop physical feedback

---

## Assistive Purpose

PEBBLE assists with study habit formation by:

- Detecting focused vs. distracted motion patterns
- Pausing the timer when distraction is detected
- Pausing when the user leaves the desk
- Providing visual and audio feedback

The goal is to reinforce productive study sessions through environmental awareness.

---

## Hardware Components

- Raspberry Pi
- MPU6050 (I2C motion sensor)
- Ultrasonic sensor (presence detection)
- 16×2 I2C LCD
- Push buttons (time setting + start)
- LEDs (state feedback)
- Buzzer (completion alert)

### GPIO Pin Mapping

- GPIO17 → Increase time button  
- GPIO27 → Decrease time button  
- GPIO22 → Start / Cancel / Shutdown button  
- GPIO19 → Buzzer (via NPN transistor driver)  
- I2C (SDA/SCL) → MPU6050 and LCD  
- GPIO pins → LEDs and Ultrasonic sensor

---


## System Architecture

Sensors:
- MPU6050 → motion classification (focused vs distracted)
- Ultrasonic → presence detection (away override)

Model:
A machine learning model was chosen instead of simple thresholds to better distinguish subtle motion patterns such as writing versus distraction.
- Decision Tree classifier (scikit-learn)
- Features extracted from 2-second motion windows
- Trained on labeled motion data

Control Logic:
- Timer only counts down when:
  - User is present
  - Motion state = focused

Outputs:
- LED indicates state (focused / distracted / away / complete)
- LCD displays timer and state
- Buzzer signals session completion

---

## Machine Learning Pipeline

### Feature Extraction
From 2-second motion windows:
- Mean acceleration
- Standard deviation of acceleration
- Acceleration range
- Gyroscope statistics
- Spike count

### Dataset
- 100 labeled motion windows
- 60 focused
- 40 distracted

### Performance
- Train accuracy: ~0.92
- Test accuracy: ~0.85
- Balanced precision and recall across classes

## Control Loop Stability

To prevent rapid state switching:

- Motion classification uses a 5-window smoothing buffer.
- A 3-of-5 majority vote determines focused vs distracted.
- Distraction alerts only trigger after sustained distraction.
- Ultrasonic presence overrides motion state.

This ensures stable behavior during typing and writing.

## Emotional Audio Feedback

A passive PWM-controlled buzzer provides expressive tones:

- Greeting tone when presence detected
- Soft descending tone when user leaves
- Alert tone for sustained distraction
- Level-complete fanfare when session finishes

Tone patterns are frequency-controlled using PWM.

---

## File Structure

```
PEBBLE/
│
├── main.py
├── timer.py
├── outputs.py
├── motion_labels.csv
├── model.pkl
│
├── sensors/
│   ├── mpu_sensor.py
│   └── ultrasonic.py
│
├── model/
│   ├── train_focus_model.py
│   └── model_inference.py
│
└── ui/
    ├──buttons.py
    └── lcd_display.py
```

---

## How To Run

### Train Model
```python3 -m model.train_focus_model --collect```

```python3 -m model.train_focus_model --train```


### Run System
```python3 main.py```


---

## Future Work (Final Project)

Planned extensions:
- Vision-based distraction detection
- Audio-based awareness
- Voice interaction (STT/TTS)
- Physical movement (servo-based orientation)
- Emotional lighting feedback
- Companion personality layer