#!/usr/bin/env python3
"""
Train and collect data for MPU-based focus classifier.

Usage examples:

Collect manually:
  python3 -m model.train_focus_model --collect

Auto-collect 40 focused windows:
  python3 -m model.train_focus_model --auto-collect --label focused --count 40

Train model:
  python3 -m model.train_focus_model --train
"""

import os
import csv
import argparse
import time
from collections import Counter

import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix

from sensors.mpu_sensor import (
    setup_mpu,
    calibrate_flat,
    collect_window_seconds,
    make_features,
)

# -----------------------------
# Configuration
# -----------------------------

FEATURE_COLS = [
    "mean_acc", "std_acc", "max_acc", "min_acc", "range_acc",
    "mean_gyro", "std_gyro", "range_gyro", "spike_count"
]

LABEL_COL = "label"
CSV_FILE = "motion_labels.csv"
MODEL_FILE = "model.pkl"

CSV_HEADER = FEATURE_COLS + [LABEL_COL]


# -----------------------------
# CSV Helpers
# -----------------------------

def write_header_if_needed():
    if os.path.exists(CSV_FILE):
        return
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(CSV_HEADER)
    print("[csv] Created new motion_labels.csv")


def append_row(row):
    write_header_if_needed()
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(row)


# -----------------------------
# Data Collection
# -----------------------------

def capture_window(label, seconds=1.0):
    acc_mags, gyro_mags = collect_window_seconds(seconds=seconds)
    features = make_features(acc_mags, gyro_mags)
    row = features + [label]
    append_row(row)
    return row


def collect_interactive():
    setup_mpu()
    calibrate_flat()

    print("\n=== Interactive Data Collection ===")
    print("Press Ctrl+C to stop.\n")

    counts = Counter()

    try:
        while True:
            label = input("Enter label ('focused' or 'distracted'): ").strip()
            if label not in ["focused", "distracted"]:
                print("Invalid label.")
                continue

            print("Collecting 1-second window...")
            capture_window(label)
            counts[label] += 1
            print("Current counts:", dict(counts))

    except KeyboardInterrupt:
        print("\nCollection stopped.")
        print("Final counts:", dict(counts))


def auto_collect(label, count=30, seconds=1.0):
    setup_mpu()
    calibrate_flat()

    print(f"\n=== Auto-Collect Mode ===")
    print(f"Collecting {count} windows labeled '{label}'")
    print("Prepare your behavior...\n")
    time.sleep(2)

    for i in range(count):
        print(f"Collecting {i+1}/{count}")
        capture_window(label, seconds=seconds)
        time.sleep(0.3)

    print("Auto collection complete.")


# -----------------------------
# Training
# -----------------------------

def load_dataset():
    if not os.path.exists(CSV_FILE):
        raise FileNotFoundError("No motion_labels.csv found. Collect data first.")

    df = pd.read_csv(CSV_FILE)

    missing = [c for c in FEATURE_COLS + [LABEL_COL] if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in CSV: {missing}")

    X = df[FEATURE_COLS].values.tolist()
    y = df[LABEL_COL].tolist()

    return X, y


def train_model():
    X, y = load_dataset()

    print("\nDataset size:", len(y))
    print("Label distribution:", dict(Counter(y)))

    if len(y) < 20:
        print("⚠ WARNING: Very small dataset.")

    if len(set(y)) < 2:
        print("⚠ ERROR: Only one class present. Cannot train.")
        return

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    clf = DecisionTreeClassifier(
        max_depth=5,
        min_samples_leaf=3,
        random_state=42
    )

    clf.fit(X_train, y_train)

    print("\nTrain accuracy:", round(clf.score(X_train, y_train), 3))
    print("Test accuracy :", round(clf.score(X_test, y_test), 3))

    print("\nClassification Report:")
    print(classification_report(y_test, clf.predict(X_test)))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, clf.predict(X_test)))

    with open(MODEL_FILE, "wb") as f:
        pickle.dump(clf, f)

    print("\nModel saved to model.pkl")


# -----------------------------
# CLI
# -----------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--collect", action="store_true")
    parser.add_argument("--auto-collect", action="store_true")
    parser.add_argument("--label", type=str, default="focused")
    parser.add_argument("--count", type=int, default=30)
    parser.add_argument("--train", action="store_true")

    args = parser.parse_args()

    if args.collect:
        collect_interactive()

    if args.auto_collect:
        if args.label not in ["focused", "distracted"]:
            print("Label must be 'focused' or 'distracted'")
            return
        auto_collect(args.label, args.count)

    if args.train:
        train_model()

    if not (args.collect or args.auto_collect or args.train):
        print("Use --collect, --auto-collect, or --train")


if __name__ == "__main__":
    main()