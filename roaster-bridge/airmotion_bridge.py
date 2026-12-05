#!/usr/bin/env python3
"""
Basic Air-Motion Roaster Bridge (skeleton)

Connects via serial (USB) and provides:
- Live temperature reading attempt (Modbus RTU)
- Big visual First Crack button
- Log of crack time + temperature

Requirements:
    pip install pyserial minimalmodbus

Note: Register addresses need to be confirmed for your specific Air-Motion model.
This is a starting point based on common Modbus setups and your Artisan config (COM4, 115200).
"""

import serial
import time
from datetime import datetime

# === Configuration (adjust to your setup) ===
PORT = "COM4"          # Change to your port (COM3, /dev/ttyUSB0, etc.)
BAUDRATE = 115200
SLAVE_ID = 1           # Common default

# Common Modbus registers (to be confirmed with your machine)
# These are placeholders based on typical roaster setups
REG_BEAN_TEMP = 0
REG_EXHAUST_TEMP = 1


def read_temperatures(ser):
    """
    Attempt to read temperatures.
    This is a skeleton — real Modbus read needs minimalmodbus or pymodbus.
    """
    # Placeholder: in real version use minimalmodbus.Instrument
    # For now, just return dummy data so the UI can be tested
    return {
        "bean_temp": 0.0,
        "exhaust_temp": 0.0,
        "timestamp": datetime.now().strftime("%H:%M:%S"),
    }


def main():
    print("=== Air-Motion Bridge (Basic) ===")
    print(f"Trying to open {PORT} at {BAUDRATE} baud...\n")

    try:
        ser = serial.Serial(PORT, BAUDRATE, timeout=1)
        print("Port opened successfully.\n")
    except Exception as e:
        print(f"Could not open port: {e}")
        print("You can still test the First Crack button below.\n")
        ser = None

    crack_marked = False
    crack_time = None
    crack_temp = None

    print("Commands:")
    print("  [Enter]  = Mark First Crack (visual alert)")
    print("  q        = Quit\n")

    while True:
        # Read temperatures if connected
        if ser and ser.is_open:
            temps = read_temperatures(ser)
            print(f"[{temps['timestamp']}] BT: {temps['bean_temp']:.1f}°C  ET: {temps['exhaust_temp']:.1f}°C", end="\r")

        # Check for user input (non-blocking would be better with a proper UI)
        user_input = input("\nPress Enter to mark First Crack (or q to quit): ").strip().lower()

        if user_input == "q":
            break

        if user_input == "" and not crack_marked:
            crack_marked = True
            crack_time = datetime.now()
            crack_temp = temps["bean_temp"] if ser else 0.0
            print("\n" + "="*50)
            print("  *** FIRST CRACK MARKED ***")
            print(f"  Time: {crack_time.strftime('%H:%M:%S')}")
            print(f"  Bean Temp: {crack_temp:.1f}°C")
            print("="*50 + "\n")

    if ser and ser.is_open:
        ser.close()
    print("Bridge closed.")


if __name__ == "__main__":
    main()
