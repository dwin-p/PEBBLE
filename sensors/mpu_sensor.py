# sensors/mpu_sensor.py
from time import time, sleep
from math import sqrt, atan2, pi
import board, busio, adafruit_mpu6050
import statistics

# Configurable params
SAMPLE_DELAY = 0.05       # seconds (50 Hz)
WINDOW_SECONDS = 0.4      # seconds
SPIKE_THRESHOLD = 0.5

# Module state (initialized when needed)
i2c = None
mpu = None
baseline_roll = 0.0

def setup_mpu():
    """Initialize I2C and MPU if not already done."""
    global i2c, mpu
    if mpu is not None:
        return
    i2c = busio.I2C(board.SCL, board.SDA)
    while not i2c.try_lock():
        pass
    i2c.unlock()
    mpu = adafruit_mpu6050.MPU6050(i2c)

def read_accel():
    """Return (ax, ay, az) in m/s^2 as floats."""
    if mpu is None:
        setup_mpu()
    try:
        ax, ay, az = mpu.acceleration
        return float(ax), float(ay), float(az)
    except Exception:
        return 0.0, 0.0, 0.0

def read_gyro():
    """Return (gx, gy, gz) in rad/s as floats."""
    if mpu is None:
        setup_mpu()
    try:
        gx, gy, gz = mpu.gyro
        return float(gx), float(gy), float(gz)
    except Exception:
        return 0.0, 0.0, 0.0

def magnitude(x, y, z):
    return sqrt(x*x + y*y + z*z)

def roll_deg():
    ax, ay, az = read_accel()
    return atan2(ay, az) * (180.0 / pi)

def calibrate_flat(duration_sec=2.0, delay=SAMPLE_DELAY):
    """Calibrate baseline roll while still. Sets module-level baseline_roll."""
    global baseline_roll
    rolls = []
    t0 = time()
    while time() - t0 < duration_sec:
        rolls.append(roll_deg())
        sleep(delay)
    baseline_roll = (sum(rolls) / len(rolls)) if rolls else 0.0
    return baseline_roll

def relative_roll():
    """Roll relative to baseline (degrees)."""
    return roll_deg() - baseline_roll

def collect_window_seconds(seconds=WINDOW_SECONDS, delay=SAMPLE_DELAY):
    """
    Collect a window of raw accel and gyro magnitudes.
    Returns: (acc_mags_list, gyro_mags_list)
    """
    acc_mags = []
    gyro_mags = []
    t0 = time()
    max_samples = 10 # safety cap to prevent infinite loop
    #while time() - t0 < seconds:
    while len(acc_mags) < max_samples:
        ax, ay, az = read_accel()
        gx, gy, gz = read_gyro()
        acc_mags.append(magnitude(ax, ay, az))
        gyro_mags.append(magnitude(gx, gy, gz))
        sleep(delay)
    return acc_mags, gyro_mags

def make_features(acc_mags, gyro_mags):
    """
    Input: lists of magnitudes (acc_mags, gyro_mags)
    Output: feature vector list in the exact order expected by the trainer:
      [mean_acc, std_acc, max_acc, min_acc, range_acc,
       mean_gyro, std_gyro, range_gyro, spike_count]
    """
    if not acc_mags:
        return [0.0]*9
    mean_acc = statistics.mean(acc_mags)
    std_acc = statistics.pstdev(acc_mags) if len(acc_mags) > 1 else 0.0
    max_acc = max(acc_mags); min_acc = min(acc_mags); range_acc = max_acc - min_acc
    mean_gyro = statistics.mean(gyro_mags) if gyro_mags else 0.0
    std_gyro = statistics.pstdev(gyro_mags) if len(gyro_mags) > 1 else 0.0
    range_gyro = (max(gyro_mags) - min(gyro_mags)) if gyro_mags else 0.0
    # spike_count: samples whose deviation from mean exceeds threshold (tunable)
    spike_count = sum(1 for v in acc_mags if abs(v - mean_acc) > SPIKE_THRESHOLD)
    return [mean_acc, std_acc, max_acc, min_acc, range_acc,
            mean_gyro, std_gyro, range_gyro, spike_count]
