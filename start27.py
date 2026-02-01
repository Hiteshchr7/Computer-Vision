import numpy as np
import cv2 as cv

# Read the chessboard image
img = cv.imread('chessboard.jpg')

# Display original image
cv.imshow('img', img)

# Convert image to grayscale
# Corner detection works on intensity changes, not color
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Convert grayscale image to float32
# cornerHarris() requires the input image to be float32
gray = np.float32(gray)

# Apply Harris Corner Detection
# blockSize = 2 → neighborhood/window size for corner detection
# ksize = 3 → aperture parameter of the Sobel operator
# k = 0.04 → Harris detector free parameter (usually 0.04–0.06)
dst = cv.cornerHarris(gray, 2, 3, 0.04)

# Dilate the result to mark corners more clearly
# Makes corner points thicker and more visible
dst = cv.dilate(dst, None)

# Mark detected corners in red on the original image
# Threshold is 1% of maximum corner response value
img[dst > 0.01 * dst.max()] = [0, 0, 255]

# Show image with detected corners
cv.imshow('dst', img)

# Wait for ESC key to exit
if cv.waitKey(0) & 0xff == 27:
    cv.destroyAllWindows()
