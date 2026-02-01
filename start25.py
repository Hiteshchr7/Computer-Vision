import numpy as np
import cv2 as cv

# Read the input image (BGR format)
img = cv.imread('smarties.png')

# Create a copy to draw detected circles
output = img.copy()

# Convert image to grayscale
# Hough Circle works on single-channel images
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Apply median blur to reduce salt-and-pepper noise
# This helps improve circle detection accuracy
gray = cv.medianBlur(gray, 5)

# Detect circles using Hough Circle Transform
circles = cv.HoughCircles(
    gray,                     # Input grayscale image
    cv.HOUGH_GRADIENT,         # Detection method
    1,                         # Inverse ratio of resolution
    20,                        # Minimum distance between detected centers
    param1=50,                 # Upper threshold for Canny edge detector
    param2=30,                 # Threshold for center detection
    minRadius=0,               # Minimum circle radius
    maxRadius=0                # Maximum circle radius
)

# Round circle parameters and convert to unsigned integers
detected_circles = np.uint16(np.around(circles))

# Loop through all detected circles
for (x, y, r) in detected_circles[0, :]:     #we could have also used "for (x, y, r) in circles[0][:]:"
    # Draw the outer circle
    cv.circle(output, (x, y), r, (0, 0, 0), 3)

    # Draw the center point of the circle
    cv.circle(output, (x, y), 2, (0, 255, 255), 3)

# Display the final output
cv.imshow('output', output)
cv.waitKey(0)
cv.destroyAllWindows()
