import cv2
import time
import numpy as np
import math
import sys
import platform
from pathlib import Path

try:
    import HandTracking as htm
except ImportError:
    import importlib.util
    module_path = Path(__file__).with_name("HandTracking.py")
    spec = importlib.util.spec_from_file_location("HandTracking", module_path)
    htm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(htm)

# Platform-specific imports
if platform.system() == "Windows":
    try:
        from ctypes import cast, POINTER
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    except ImportError:
        print("pycaw is required on Windows. Please install it with 'pip install pycaw comtypes'.")
        sys.exit(1)

import subprocess

################################
wCam, hCam = 640, 480
################################

cap = cv2.VideoCapture(0)  # Default to camera 0
cap.set(3, wCam)
cap.set(4, hCam)
pTime = 0

detector = htm.handDetector(detectionCon=0.7, maxHands=1)

# Platform-specific volume setup
if platform.system() == "Windows":
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(
        IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volRange = volume.GetVolumeRange()
    minVol = volRange[0]
    maxVol = volRange[1]
elif platform.system() == "Darwin":
    minVol = 0
    maxVol = 100
    def set_mac_volume(vol):
        vol = int(np.clip(vol, 0, 100))
        subprocess.call(["osascript", "-e", f"set volume output volume {vol}"])
else:
    print("This script currently supports only Windows and macOS.")
    sys.exit(1)

vol = 0
volBar = 400
volPer = 0
area = 0
colorVol = (255, 0, 0)
cVol = 0

while True:
    success, img = cap.read()
    if not success:
        print("Failed to read from camera.")
        break
    # Find Hand
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img, draw=True)
    if len(lmList) != 0:
        # Filter based on size
        area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1]) // 100
        if 250 < area < 1000:
            # Find Distance between index and Thumb
            length, img, lineInfo = detector.findDistance(4, 8, img)
            # Convert Volume
            if platform.system() == "Windows":
                volBar = np.interp(length, [50, 200], [400, 150])
                volPer = np.interp(length, [50, 200], [0, 100])
            elif platform.system() == "Darwin":
                volBar = np.interp(length, [50, 200], [400, 150])
                volPer = np.interp(length, [50, 200], [0, 100])
            # Reduce Resolution to make it smoother
            smoothness = 10
            volPer = smoothness * round(volPer / smoothness)
            # Check fingers up
            fingers = detector.fingersUp()
            # If pinky is down set volume
            if not fingers[4]:
                if platform.system() == "Windows":
                    volume.SetMasterVolumeLevelScalar(volPer / 100, None)
                elif platform.system() == "Darwin":
                    set_mac_volume(volPer)
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                colorVol = (0, 255, 0)
            else:
                colorVol = (255, 0, 0)
    # Drawings
    cv2.rectangle(img, (50, 150), (85, 400), (255, 0, 0), 3)
    cv2.rectangle(img, (50, int(volBar)), (85, 400), (255, 0, 0), cv2.FILLED)
    cv2.putText(img, f'{int(volPer)} %', (40, 450), cv2.FONT_HERSHEY_COMPLEX,
                1, (255, 0, 0), 3)
    if platform.system() == "Windows":
        cVol = int(volume.GetMasterVolumeLevelScalar() * 100)
    elif platform.system() == "Darwin":
        cVol = int(volPer)
    cv2.putText(img, f'Vol Set: {int(cVol)}', (400, 50), cv2.FONT_HERSHEY_COMPLEX,
                1, colorVol, 3)
    # Frame rate
    cTime = time.time()
    fps = 1 / (cTime - pTime) if cTime != pTime else 0
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (40, 50), cv2.FONT_HERSHEY_COMPLEX,
                1, (255, 0, 0), 3)
    cv2.imshow("Img", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
