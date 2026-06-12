# Hand Gesture Trackpad & Mouse Controller

A device-independent, Python-based tool that allows you to control your mouse cursor and perform clicks, drags, scrolls, and zooming using hand gestures via your webcam.

## Features
- **Cursor Control**: Move index finger to move cursor.
- **Left Click**: Pinch Index + Thumb.
- **Right Click**: Pinch Middle + Thumb.
- **Drag & Drop**: Pinch Index + Thumb and move.
- **Scroll**: Extend Index + Middle fingers and move hand Up/Down.
- **Zoom**: In Scroll mode, spread fingers (Index/Middle) to Zoom In/Out.
- **Multitasking**:
  - **Task View**: 3 fingers up.
  - **Show Desktop**: 4 fingers up.
- **Safety**: Press 'Q' to quit immediately.

## Requirements
- Python 3.9+
- Webcam

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the main script:
   ```bash
   python main.py
   ```
2. Ensure your hand is visible to the camera.
3. **Gestures**:
   - **Move**: Point with Index finger.
   - **Click**: Pinch Index and Thumb (quick).
   - **Drag**: Pinch Index and Thumb and hold while moving.
   - **Scroll**: clearly show Index and Middle fingers (making a 'V' or 'U' shape) and move hand vertically.
   - **Zoom**: In Scroll posture, move fingers closer/apart.

## Configuration
Edit `config.py` to adjust:
- `SMOOTHING_FACTOR`: Higher = smoother but more lag.
- Sensitivity thresholds.
- Camera index.
