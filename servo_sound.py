import serial
import winsound
import time

# COM port of ESP8266
COM_PORT = 'COM6'
BAUD = 115200
THRESHOLD = 50  # km/h

# Open serial connection
ser = serial.Serial(COM_PORT, BAUD, timeout=1)
time.sleep(2)  # Wait for ESP to reset

print("Listening for speed from ESP8266...")

while True:
    try:
        data = ser.readline().decode(errors='ignore').strip()
        if not data:
            continue

        # Keep only digits and dot
        data_clean = ''.join(c for c in data if c.isdigit() or c == '.')
        if not data_clean:
            continue

        speed = float(data_clean)
        print(f"Speed: {speed} km/h")


        if speed > THRESHOLD:
            print("SPEED > 5! Beep!")
            winsound.Beep(4000, 100)
            time.sleep(0.1)

    except Exception as e:
        print("Error:", e)
        time.sleep(0.5)