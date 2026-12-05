# Face Tracking Pan-Tilt System 🤖📸

A real-time face tracking system that drives a 2-DOF (degrees of freedom) pan-tilt mechanism from a webcam
using computer vision. Python detects the face; the Arduino moves two servos so the camera follows it.

<p align="center">
  <img src="assets/face-detection-sample.png" width="300" alt="Face detection sample">
  <img src="assets/3d-pan-tilt-design.png" width="300" alt="Pan-tilt mechanism designed in Fusion 360">
  <img src="assets/circuit-schematic.jpg" width="300" alt="Circuit schematic">
</p>

## 🚀 How It Works

```mermaid
flowchart LR
  C["USB webcam"] --> P["Python + OpenCV<br/>Haar cascade face detection"]
  P -- "x,y over serial (9600 baud)" --> A["Arduino Uno"]
  A -- "PWM" --> S["2x MG90S servos<br/>pan + tilt"]
  S -. "moves" .-> C
```

1. **Detection:** the script reads 640x480 frames and finds faces with OpenCV's Haar cascade classifier.
2. **Processing:** the center of the largest face is sent to the Arduino as `x,y\n`.
3. **Action:** the Arduino maps the pixel position to servo angles (0–180°) and moves the servos.

## 🛠 Hardware & Tools
- **Microcontroller:** Arduino Uno
- **Servos:** 2x TowerPro MG90S (pan & tilt)
- **Camera:** Everest USB webcam
- **Mechanical design:** custom 3D-printed pan-tilt mount designed in **Fusion 360**
- **Communication:** serial, 9600 baud

## 💻 Tech Stack
- **Python:** OpenCV (image processing), PySerial (communication)
- **C++:** Arduino (servo control)
- **Computer vision:** Haar cascade classifier (bundled with OpenCV)

## 📂 Project Structure
- `src/face_detection_and_tracking.py` — face detection and serial output
- `src/face_tracking_control.ino` — Arduino servo control
- `assets/` — 3D design render, circuit schematic, detection sample

## 🔧 Setup
1. **Hardware:** connect the pan servo to pin 9 and the tilt servo to pin 10.
2. **Arduino:** upload `src/face_tracking_control.ino`.
3. **Python:**
   ```bash
   pip install -r requirements.txt
   python src/face_detection_and_tracking.py --port COM4 --camera 1
   ```
   Use your Arduino's port (`COM…` on Windows, `/dev/ttyACM0` on Linux) and camera index (`0` is usually the
   built-in webcam). Press `q` to quit.

## 🔭 Possible Improvements
- **Closed-loop control:** the camera moves with the servos, so mapping the face position directly to an angle
  is an open-loop approximation. A proportional (P) or PID controller that moves the servos by a small step
  proportional to the face's distance from the frame center would track more smoothly.
- **Detection:** a DNN face detector (e.g. OpenCV's YuNet) is more robust to angle and lighting than Haar cascades.

## 📐 Mechanical Design
The pan-tilt mechanism was designed in **Fusion 360** for 3D printing, giving a compact and stable mount for the
camera and servos.
