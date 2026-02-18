#include <Servo.h>


Servo myServoX;

Servo myServoY;


int servoXPin = 9; int servoYPin = 10;


void setup() { Serial.begin(9600); myServoX.attach(servoXPin); myServoY.attach(servoYPin);
}


void loop() {

if (Serial.available() > 0) {

String data = Serial.readStringUntil('\n'); int commaIndex = data.indexOf(',');


if (commaIndex != -1) {

String xCoord = data.substring(0, commaIndex); String yCoord = data.substring(commaIndex + 1);
 

int x = xCoord.toInt(); int y = yCoord.toInt();



int servoXAngle = map(x, 0, 640, 0, 180);

int servoYAngle = map(y, 0, 480, 0, 180);


myServoX.write(servoXAngle); myServoY.write(servoYAngle);
}

}

}