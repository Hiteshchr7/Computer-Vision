import numpy as np
import cv2 as cv

# Read the input image
img = cv.imread('pic1.png')

# Convert image to grayscale
# Corner detection works on single-channel images
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Shi-Tomasi corner detection
# 100  → maximum number of corners to detect
# 0.01 → quality level (minimum accepted corner quality)
# 10   → minimum distance between detected corners
corners = cv.goodFeaturesToTrack(gray, 100, 0.01, 10) 

# Convert floating-point corner coordinates to integers
# Required because drawing functions need integer pixel values
corners = np.int64(corners)
print(corners)
# Loop over each detected corner
for i in corners:
    # i has shape (1, 2) → flatten it to (x, y)
    x, y = i.ravel()

    # Draw a small filled circle at each corner location
    cv.circle(img, (x, y), 3, [255, 0, 255], -1)

# Display the result
cv.imshow('Shi-Tomasi Corner Detector', img)

# Wait until ESC key is pressed
if cv.waitKey(0) & 0xff == 27:
    cv.destroyAllWindows()
