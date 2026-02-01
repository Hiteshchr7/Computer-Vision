import cv2  # Import OpenCV library
import numpy as np  # Import NumPy for numerical operations

def nothing(x):  # Callback function for trackbars (does nothing here)
    pass

# Create a window named "Tracking" to host trackbars
cv2.namedWindow("Tracking")

# Create trackbars for Lower HSV values in the "Tracking" window
cv2.createTrackbar("LH", "Tracking", 0, 255, nothing)  # Lower Hue
cv2.createTrackbar("LS", "Tracking", 0, 255, nothing)  # Lower Saturation
cv2.createTrackbar("LV", "Tracking", 0, 255, nothing)  # Lower Value

# Create trackbars for Upper HSV values in the "Tracking" window
cv2.createTrackbar("UH", "Tracking", 255, 255, nothing)  # Upper Hue
cv2.createTrackbar("US", "Tracking", 255, 255, nothing)  # Upper Saturation
cv2.createTrackbar("UV", "Tracking", 255, 255, nothing)  # Upper Value

# Infinite loop to continuously update the frames and mask
while True:
    frame = cv2.imread('itachi.png')  # Read the image file in each loop iteration

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)  # Convert BGR image to HSV color space
    cv2.imshow("HSV Image",hsv)  # Display the original image
    # Get current positions of the lower HSV trackbars
    l_h = cv2.getTrackbarPos("LH", "Tracking")
    l_s = cv2.getTrackbarPos("LS", "Tracking")
    l_v = cv2.getTrackbarPos("LV", "Tracking")

    # Get current positions of the upper HSV trackbars
    u_h = cv2.getTrackbarPos("UH", "Tracking")
    u_s = cv2.getTrackbarPos("US", "Tracking")
    u_v = cv2.getTrackbarPos("UV", "Tracking")

    # Create NumPy arrays for lower and upper HSV bounds
    l_b = np.array([l_h, l_s, l_v]) # Lower bound array   
    u_b = np.array([u_h, u_s, u_v]) # Upper bound array 

    # Create a mask by thresholding the HSV image within the lower and upper bounds
    mask = cv2.inRange(hsv, l_b, u_b)   # the inRange function creates a binary mask where binary mask is defined as white pixels for the pixels within the range and black pixels for the pixels outside the range.

    # Apply the mask to the original image using bitwise AND to extract the colored region
    res = cv2.bitwise_and(frame, frame, mask=mask)

    # Display the original image
    cv2.imshow("frame", frame)

    # Display the binary mask
    #cv2.imshow("mask", mask)

    # Display the result after masking
    cv2.imshow("res", res)

    key = cv2.waitKey(1)  # Wait 1 ms for a key press
    if key == 27:  # If 'Esc' key is pressed
        break      # Exit the loop

# Destroy all OpenCV windows and release resources
cv2.destroyAllWindows()
