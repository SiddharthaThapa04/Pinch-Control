# 🖐️ Gesture Volume Control

> Control your system volume hands-free using pinch gestures — powered by MediaPipe and OpenCV.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-lightgrey)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Overview

Gesture Volume Control uses your webcam to track hand landmarks in real time. By measuring the distance between your **thumb and index finger**, it maps the pinch distance to your system volume — no keyboard or mouse needed.

Two modes are available:
- **`main.py`** — Standard mode: pinch distance → volume, always active.
- **`app/AdvancedMain.py`** — Advanced mode: only adjusts volume when your **pinky finger is down**, giving you more deliberate control.

---

## ✨ Features

- 🤌 Real-time pinch gesture detection via webcam
- 🔊 Native system volume control (Windows & macOS)
- 🧠 Powered by MediaPipe's hand landmark model (auto-downloaded on first run)
- 🪶 Lightweight — no heavy ML framework required at runtime
- 🔧 Modular architecture — reusable `HandTracking.py` detector you can plug into other projects

---

## 🗂️ Project Structure

```
gesture-volume-control/
├── main.py                  # Standard entry point
├── requirements.txt         # Python dependencies
└── app/
    ├── AdvancedMain.py      # Advanced entry point (pinky-gate filter)
    ├── HandTracking.py      # Reusable hand landmark detector
    └── models/              # Auto-populated on first run
        └── hand_landmarker.task
```

---

## 🖥️ Platform Support

| Platform | Volume Backend | Status |
|----------|---------------|--------|
| Windows  | `pycaw` + `comtypes` | ✅ Supported |
| macOS    | `osascript` (built-in) | ✅ Supported |
| Linux    | — | ⚠️ Not supported out of the box (see [Adding Linux Support](#-adding-linux-support)) |

---

## ⚙️ Requirements

- Python **3.10+**
- A working **webcam**
- Dependencies listed in `requirements.txt`

---

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/gesture-volume-control.git
   cd gesture-volume-control
   ```

2. **Create and activate a virtual environment** *(recommended)*
   ```bash
   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate

   # Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   > **Windows:** `pycaw` and `comtypes` are installed automatically for audio control.  
   > **macOS:** No extra packages needed — volume is controlled via built-in `osascript`.

4. **Model download (first run only)**  
   `HandTracking.py` automatically downloads `hand_landmarker.task` into `app/models/` on first launch. An internet connection is required for this step.

---

## 🎮 Usage

### Standard Mode
```bash
python main.py
```

### Advanced Mode *(pinky-gate filter)*
```bash
python app/AdvancedMain.py
```

### How to control volume

| Gesture | Action |
|---------|--------|
| Pinch fingers **close together** | Volume **down** |
| Spread fingers **far apart** | Volume **up** |
| *(Advanced)* Raise pinky | Gesture **paused** |
| *(Advanced)* Lower pinky | Gesture **active** |
| Press `q` | **Quit** the app |

---

## 🛠️ Configuration

### Change Camera Index
If you have multiple cameras and the wrong one opens, edit `cv2.VideoCapture(0)` in `main.py` or `app/AdvancedMain.py`:
```python
# Default: camera 0
cap = cv2.VideoCapture(0)

# Switch to second camera
cap = cv2.VideoCapture(1)
```

### Volume Sensitivity
The pinch distance is mapped linearly to the volume range. You can tune the min/max distance thresholds in `main.py` and `AdvancedMain.py` to suit your hand size and webcam distance.

---

## 🐧 Adding Linux Support

Linux is not supported out of the box, but you can add it using `pulsectl` or `amixer`:

```bash
pip install pulsectl
```

```python
import pulsectl

def set_volume_linux(volume: float):
    """Set system volume on Linux via PulseAudio. volume: 0.0 to 1.0"""
    with pulsectl.Pulse('volume-control') as pulse:
        for sink in pulse.sink_list():
            pulse.volume_set_all_chans(sink, volume)
```

Then add a Linux branch alongside the existing Windows/macOS detection in your volume control logic.

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| `ImportError` on launch | Ensure all dependencies are installed in the **same Python environment** used to run the script |
| Webcam not detected | Check camera permissions; verify no other app has the camera open |
| macOS camera access denied | Go to **System Settings → Privacy & Security → Camera** and grant access to your terminal app, or run `tccutil reset Camera` |
| Model not downloading | Ensure you have an active internet connection on first run; the model is fetched from Google's servers |
| Volume not changing | On Windows, verify `pycaw` installed correctly; on macOS, test `osascript -e 'set volume output volume 50'` in Terminal |

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `opencv-python` | Webcam capture and display |
| `mediapipe` | Hand landmark detection |
| `pycaw` *(Windows only)* | System audio control |
| `comtypes` *(Windows only)* | COM interface for pycaw |

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 🙏 Credits

- [**MediaPipe**](https://google.github.io/mediapipe/) — Hand tracking and landmark detection
- [**pycaw**](https://github.com/AndreMiras/pycaw) — Windows audio control

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

*Enjoy hands-free volume control! 🎵*
