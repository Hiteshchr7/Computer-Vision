

import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt

# Read the image in BGR color format (default in OpenCV)
img = cv.imread("lena.jpg")

# --- OPTIONAL: Creating a synthetic grayscale image (commented out) ---
# img = np.zeros((200,200), np.uint8)   # Create a black image of size 200x200
# cv.rectangle(img, (0, 100), (200, 200), (255), -1)  # White rectangle
# cv.rectangle(img, (0, 50), (100, 100), (127), -1)   # Gray rectangle

# cv.split()
# WHAT IT DOES:
# Splits a multi-channel image into its individual color channels
# For a BGR image → returns Blue, Green, Red channels separately
# HOW IT IS USED HERE:
# We separate the image into B, G, R to analyze each channel independently
b, g, r = cv.split(img)

# Display original image
cv.imshow("img", img)

# Display individual color channels
# These are grayscale images representing intensity of each channel
cv.imshow("b", b)
cv.imshow("g", g)
cv.imshow("r", r)

# ravel()
# WHAT IT DOES:
# Converts a 2D array into a 1D array
# HOW IT IS USED HERE:
# Histogram functions need a 1D list of pixel intensities

# plt.hist()
# WHAT IT DOES:
# Plots histogram (frequency of pixel values)
# HOW IT IS USED HERE:
# We plot intensity distribution of each color channel
plt.hist(b.ravel(), 256, [0, 256])   # Blue channel histogram
plt.hist(g.ravel(), 256, [0, 256])   # Green channel histogram
plt.hist(r.ravel(), 256, [0, 256])   # Red channel histogram

# cv.calcHist()
# WHAT IT DOES:
# Calculates histogram using OpenCV (faster & more precise than matplotlib)
# PARAMETERS:
# [img]     → list of images
# [0]       → channel index (0 = Blue, 1 = Green, 2 = Red)
# None      → no mask (use entire image)
# [256]     → number of bins
# [0,256]   → pixel intensity range
# HOW IT IS USED HERE:
# Computes histogram for the BLUE channel of the image
hist = cv.calcHist([img], [0], None, [256], [0, 256])

# Plot the OpenCV-calculated histogram
plt.plot(hist)
plt.show()

cv.waitKey(0)
cv.destroyAllWindows()
