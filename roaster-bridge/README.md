# Air-Motion Roaster Bridge (Basic)

Skeleton code to connect to an Air-Motion roaster via USB/serial and mark the First Crack visually.

## Status

This is a starting point. The Modbus register addresses still need to be confirmed for your specific model.

## Requirements

```bash
pip install pyserial minimalmodbus
```

## Usage

1. Connect the roaster via USB.
2. Edit `PORT` in the script if needed (default COM4).
3. Run:

```bash
python airmotion_bridge.py
```

4. Press Enter when you hear (or see) the First Crack.

## Next steps

- Confirm exact Modbus registers with Air-Motion or by sniffing Artisan communication.
- Add proper real-time Modbus reading.
- Add microphone-based crack detection.
- Improve the visual alert (full screen flash, etc.).
