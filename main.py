#Learning Gesture Control using OpenCV

import cv2
import numpy as np

#Set-up the camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

while True:
    #Capture frame by frame
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    #Convert the frame to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    #Define the range of skin color in HSV
    lower_skin = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin = np.array([20, 255, 255], dtype=np.uint8)

    #Create a mask to detect skin color
    mask = cv2.inRange(hsv, lower_skin, upper_skin)

    #Apply mask to the original frame
    result = cv2.bitwise_and(frame, frame, mask=mask)

    #Find contours in the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    #Draw contours on the result frame
    if contours:
        max_contour = max(contours, key=cv2.contourArea)
        if cv2.contourArea(max_contour) > 500:
        
        #Draw bouding box around the largest contour
            x, y, w, h = cv2.boundingRect(max_contour)
            cv2.rectangle(result, (x, y), (x + w, y + h), (0, 255, 0), 2)

            #Draw circle at the center of the bounding box
            center_x = x + w // 2
            center_y = y + h // 2
            cv2.circle(result, (center_x, center_y), 5, (0, 0, 255), -1)

    #Display the resulting frame
    cv2.imshow('Original Frame', frame)
    cv2.imshow('Gesture Control', result)

    #Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#Release the camera and close all windows
cap.release()
cv2.destroyAllWindows()