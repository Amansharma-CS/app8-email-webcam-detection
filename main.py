import cv2
import time

video = cv2.VideoCapture(0)
time.sleep(1) # we put this outside the loop so that camera sleeps only for one time
while True:

    check, frame = video.read()
    cv2.imshow("My Video", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

video.release()