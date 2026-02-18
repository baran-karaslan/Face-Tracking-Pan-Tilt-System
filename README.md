# Face Tracking Pan-Tilt System 🤖📸

This project is a real-time face tracking system that synchronizes a 2-DOF (Degrees of Freedom) Pan-Tilt mechanism with a webcam using Computer Vision. The system detects human faces via Python and adjusts the servo motors via Arduino to keep the face centered in the frame.

## 🚀 How It Works
1.  **Detection:** A Python script captures video from the **Everest Webcam** and uses the **Haar Cascade** algorithm to identify faces.
2.  **Processing:** The center coordinates of the detected face are calculated and sent to the **Arduino Uno** via Serial communication.
3.  **Action:** The Arduino maps these coordinates to servo angles and moves the **MG90S Servos** to track the movement.

---

## 🛠 Hardware & Tools
- **Microcontroller:** Arduino Uno
- **Servos:** 2x TowerPro MG90S (Pan & Tilt)
- **Camera:** Everest USB Webcam
- **Mechanical Design:** Custom 3D Pan-Tilt mechanism designed in **Fusion 360**
- **Communication:** Serial (9600 Baud Rate)

---

## 💻 Tech Stack
- **Python:** OpenCV (Image Processing), PySerial (Communication)
- **C++:** Arduino IDE (Servo Control)
- **AI:** Haar Cascade Classifier

---

## 📂 Project Structure
- `src/`: Contains Python face tracking script and Arduino (.ino) code.
- `assets/`: 3D design renders, circuit schematics, and project photos.
- `data/`: Pre-trained Haar Cascade XML file.

---

## 🔧 Setup & Installation
1.  **Hardware:** Connect servos to Pin 9 (X) and Pin 10 (Y) on Arduino.
2.  **Arduino:** Upload the `.ino` code located in the `src/` folder.
3.  **Python:** * Install requirements: `pip install -r requirements.txt`
    * Update the `COM` port in the script to match your Arduino.
    * Run the script: `python face_tracking.py`

---

## 📐 Mechanical Design
The Pan-Tilt mechanism was designed in **Fusion 360** for 3D printing, ensuring a compact and stable mount for the camera and servos.