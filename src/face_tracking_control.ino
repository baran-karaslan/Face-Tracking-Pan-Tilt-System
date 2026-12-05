#include <Servo.h>

// Receives "x,y\n" (face center in a 640x480 frame) from Python and moves the servos.

Servo myServoX;  // pan
Servo myServoY;  // tilt

const int servoXPin = 9;
const int servoYPin = 10;

void setup() {
  Serial.begin(9600);
  myServoX.attach(servoXPin);
  myServoY.attach(servoYPin);
}

void loop() {
  if (Serial.available() > 0) {
    String data = Serial.readStringUntil('\n');
    int commaIndex = data.indexOf(',');

    if (commaIndex != -1) {
      int x = data.substring(0, commaIndex).toInt();
      int y = data.substring(commaIndex + 1).toInt();

      // Pixel position -> servo angle, kept inside the servo's 0..180 range
      int servoXAngle = constrain(map(x, 0, 640, 0, 180), 0, 180);
      int servoYAngle = constrain(map(y, 0, 480, 0, 180), 0, 180);

      myServoX.write(servoXAngle);
      myServoY.write(servoYAngle);
    }
  }
}
