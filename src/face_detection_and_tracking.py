"""Detects a face with OpenCV and sends its center to the Arduino over serial.

Usage:
    python src/face_detection_and_tracking.py --port COM4 --camera 1

Press "q" in the video window to quit.
"""
import argparse

import cv2
import serial

# The Arduino maps x 0..640 and y 0..480 to servo angles, so the frame must have this size.
FRAME_WIDTH = 640
FRAME_HEIGHT = 480


def main():
    parser = argparse.ArgumentParser(description="Face tracking pan-tilt controller")
    parser.add_argument("--port", default="COM4", help="Arduino serial port, e.g. COM4 or /dev/ttyACM0")
    parser.add_argument("--camera", type=int, default=1, help="Camera index (0 = built-in webcam)")
    args = parser.parse_args()

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

    video_capture = cv2.VideoCapture(args.camera)
    video_capture.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    video_capture.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    arduino = serial.Serial(args.port, 9600, timeout=0.1)

    try:
        while True:
            ret, frame = video_capture.read()
            if not ret:
                print("Could not read from the camera. Check the --camera index.")
                break

            frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))
            frame = cv2.flip(frame, 1)  # mirror image, so moving left looks like left
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

            if len(faces) > 0:
                # Track the largest (closest) face
                x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
                center_x = x + w // 2
                center_y = y + h // 2
                cv2.circle(frame, (center_x, center_y), 5, (0, 255, 0), -1)

                arduino.write(f"{center_x},{center_y}\n".encode())

            cv2.imshow("Video", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        video_capture.release()
        arduino.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
