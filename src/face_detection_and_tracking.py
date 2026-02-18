import cv2 import serial


face_cascade	=	cv2.CascadeClassifier(cv2.data.haarcascades	+ 'haarcascade_frontalface_default.xml')


video_capture = cv2.VideoCapture(1)

ArduinoSerial = serial.Serial('com4', 9600, timeout=0.1)
 
while True:

ret, frame = video_capture.read() frame = cv2.flip(frame, 1)
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))


face_x, face_y, face_w, face_h = 0, 0, 0, 0


for (x, y, w, h) in faces:

cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2) face_x, face_y, face_w, face_h = x, y, w, h

if face_w > 0 and face_h > 0: face_center_x = face_x + face_w // 2 face_center_y = face_y + face_h // 2
cv2.circle(frame, (face_center_x, face_center_y), 5, (0, 255, 0), -1)


data_to_send = f"{face_center_x},{face_center_y}\n" ArduinoSerial.write(data_to_send.encode())

cv2.imshow('Video', frame)


if cv2.waitKey(1) & 0xFF == ord('q'): break
 
video_capture.release() cv2.destroyAllWindows()