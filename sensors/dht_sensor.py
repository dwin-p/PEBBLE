# dht_sensor.py

import adafruit_dht
import board

DATA_PIN = board.D26

sensor = None


def init_dht():
    global sensor
    sensor = adafruit_dht.DHT11(DATA_PIN)


def read_temp_humidity():
    """
    Returns:
        (temp_c, humidity) or (None, None)
    """
    global sensor

    if sensor is None:
        return None, None

    try:
        temp_c = sensor.temperature
        humidity = sensor.humidity

        if temp_c is not None and humidity is not None:
            return float(temp_c), float(humidity)

    except RuntimeError:
        pass

    return None, None