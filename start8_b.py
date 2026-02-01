import cv2  # Import OpenCV library
import numpy as np  # Import NumPy for numerical operations

def nothing(x):  # Callback function for trackbars (does nothing here)
    pass

# Initialize video capture from the default webcam (0)
cap = cv2.VideoCapture(0)

# Create a window named "Tracking" to host the HSV trackbars
cv2.namedWindow("Tracking")

# Create trackbars for lower HSV values in the "Tracking" window
cv2.createTrackbar("LH", "Tracking", 0, 255, nothing)  # Lower Hue
cv2.createTrackbar("LS", "Tracking", 0, 255, nothing)  # Lower Saturation
cv2.createTrackbar("LV", "Tracking", 0, 255, nothing)  # Lower Value

# Create trackbars for upper HSV values in the "Tracking" window
cv2.createTrackbar("UH", "Tracking", 255, 255, nothing)  # Upper Hue
cv2.createTrackbar("US", "Tracking", 255, 255, nothing)  # Upper Saturation
cv2.createTrackbar("UV", "Tracking", 255, 255, nothing)  # Upper Value

# Infinite loop to read frames from the webcam and apply HSV tracking
while True:
    _, frame = cap.read()  # Capture a frame from the webcam

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)  # Convert captured frame to HSV color space

    # Get current positions of the lower HSV trackbars
    l_h = cv2.getTrackbarPos("LH", "Tracking")
    l_s = cv2.getTrackbarPos("LS", "Tracking")
    l_v = cv2.getTrackbarPos("LV", "Tracking")

    # Get current positions of the upper HSV trackbars
    u_h = cv2.getTrackbarPos("UH", "Tracking")
    u_s = cv2.getTrackbarPos("US", "Tracking")
    u_v = cv2.getTrackbarPos("UV", "Tracking")

    # Create NumPy arrays for lower and upper HSV bounds
    l_b = np.array([l_h, l_s, l_v])
    u_b = np.array([u_h, u_s, u_v])

    # Create a mask by thresholding the HSV image within the lower and upper bounds
    mask = cv2.inRange(hsv, l_b, u_b)

    # Apply the mask to the original frame using bitwise AND to extract the selected color
    res = cv2.bitwise_and(frame, frame, mask=mask)

    # Display the original frame, mask, and resulting filtered image
    cv2.imshow("frame", frame)
    #cv2.imshow("mask", mask)
    cv2.imshow("res", res)

    key = cv2.waitKey(1)  # Wait 1 ms for a key press
    if key == 27:  # If 'Esc' key is pressed
        break      # Exit the loop

# Release the webcam and destroy all OpenCV windows
cap.release()
cv2.destroyAllWindows()
