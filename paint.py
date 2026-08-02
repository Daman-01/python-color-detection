import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# Set lower resolution for speed
cap.set(3, 640)
cap.set(4, 480)

canvas = np.zeros((480, 640, 3), dtype=np.uint8)

# Blue color range
lower_blue = np.array([100, 150, 50])
upper_blue = np.array([140, 255, 255])

prev_x, prev_y = None, None

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # Smooth mask (important for stability)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        c = max(contours, key=cv2.contourArea)

        if cv2.contourArea(c) > 1000:
            x, y, w, h = cv2.boundingRect(c)
            cx = x + w // 2
            cy = y + h // 2

            cv2.circle(frame, (cx, cy), 8, (0, 0, 255), -1)

            if prev_x is not None:
               cv2.line(canvas, (prev_x, prev_y), (cx, cy), (255, 0, 0), 5)

            prev_x, prev_y = cx, cy
    else:
        prev_x, prev_y = None, None

    # Combine frame + canvas
    combined = cv2.addWeighted(frame, 0.7, canvas, 0.3, 0)

    cv2.imshow("Virtual Paint", combined)
    cv2.imshow("Mask", mask)

    key = cv2.waitKey(1)

    if key == 27:
        break
    elif key == ord('c'):
        canvas = np.zeros((480, 640, 3), dtype=np.uint8)

cap.release()
cv2.destroyAllWindows()