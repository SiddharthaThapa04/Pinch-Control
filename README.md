# Gesture Volume Control

Control your device's volume using hand gestures (pinch in/out) via your webcam, powered by OpenCV and MediaPipe.

## Features

- Detects hand and finger landmarks using your webcam
- Pinching gesture (thumb and index finger) controls system volume
- Works on **Windows** (via pycaw) and **macOS** (via osascript)
- Simple project layout:
  - `main.py` is the root entry point
  - `app/AdvancedMain.py` is the advanced version
  - `app/HandTracking.py` contains the reusable detector

## Requirements

- Python 3.10+ is recommended
- Webcam
- See `requirements.txt` for dependencies

## Installation

1. Clone this repository or download the files.
2. Create and activate a virtual environment if you want an isolated setup.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   - On **Windows**, this will install `pycaw` and `comtypes` for volume control.
   - On **macOS**, no extra packages are needed for volume control (uses built-in `osascript`).
4. On the first run, the hand-tracking model is downloaded automatically into `app/models/`.

## Usage

Run the root entry point:

```bash
python main.py
```

Or run the advanced version directly:

```bash
python app/AdvancedMain.py
```

- Make a pinching gesture (thumb and index finger) in front of your webcam.
- The distance between your fingers will control the system volume.
- On the advanced version, only sets volume if your pinky is down (for more control).
- Press `q` to quit.

## Notes

- **Camera Index:** The scripts default to camera index 0. Change `cv2.VideoCapture(0)` if you have multiple cameras.
- **macOS Camera Permission:** If OpenCV says camera access is denied, grant camera access to your terminal app in System Settings or reset permissions with `tccutil reset Camera`.
- **First Run Model Download:** `app/HandTracking.py` downloads `hand_landmarker.task` the first time it runs. If you are offline, download is required before the app can start hand detection.
- **Platform Support:**
  - Windows: Uses `pycaw` for volume control.
  - macOS: Uses `osascript` for volume control.
  - Linux: Not supported out of the box, but can be added.
- **Project Files:**
  - `main.py` imports the hand detector from `app/`.
  - `app/HandTracking.py` contains the reusable hand detection helper.
  - `app/AdvancedMain.py` adds extra gesture filtering.
- **Troubleshooting:**
  - If you get import errors, ensure all dependencies are installed in the same Python environment you use to run the scripts.
  - If the webcam does not work, check camera permissions and verify the camera is not already in use by another app.

## Credits

- [MediaPipe](https://google.github.io/mediapipe/) for hand tracking
- [pycaw](https://github.com/AndreMiras/pycaw) for Windows audio control

---

Enjoy hands-free volume control!
