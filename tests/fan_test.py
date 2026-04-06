# fan_test.py

# from time import sleep
# from sensors.dht_sensor import init_dht, read_temp_humidity
# from outputs.fan_control import init_fan, fan_on, fan_off, update_fan_from_temp


# def main():
#     print("=== FAN + TEMP TEST ===")
#     print("Press Ctrl+C to stop\n")

#     # Initialize hardware
#     init_dht()
#     init_fan()

#     try:
#         while True:
#             temp, humidity = read_temp_humidity()

#             if temp is not None:
#                 print(f"Temp: {temp:.1f}°C | Humidity: {humidity}%")

#                 update_fan_from_temp(temp)

#             else:
#                 print("Sensor read failed...")

#             sleep(2)

#     except KeyboardInterrupt:
#         print("\nStopping test...")

#         # Ensure fan turns off
#         fan_off()

#         print("Fan OFF. Done.")


# if __name__ == "__main__":
#     main()

from time import sleep
from sensors.dht_sensor import init_dht, read_temp_humidity
from outputs.fan_control import init_fan, update_fan_from_temp

print("Starting temperature-controlled fan test...")

init_dht()
init_fan()

try:
    while True:
        temp, humidity = read_temp_humidity()

        if temp is not None:
            print(f"Temp: {temp:.1f}°C | Humidity: {humidity:.1f}%")

            update_fan_from_temp(temp)

        else:
            print("Sensor read failed")

        sleep(2)

except KeyboardInterrupt:
    print("Stopping test")