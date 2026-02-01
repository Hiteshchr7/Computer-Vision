import cv2 as cv           
import numpy as np        

# Read the image in grayscale mode
# '0' means the image is loaded as a single-channel grayscale image
img = cv.imread('sudoku.png', 0)

# Apply simple binary thresholding
# 127 → threshold value
# 255 → maximum value assigned to pixels above the threshold
# cv.THRESH_BINARY:
#   if pixel value > 127 → set to 255 (white)
#   else → set to 0 (black)
# '_' stores the returned threshold value which we don't need
_, th1 = cv.threshold(img, 127, 255, cv.THRESH_BINARY)

# Apply adaptive mean thresholding
# 255 → maximum value assigned to thresholded pixels
# cv.ADAPTIVE_THRESH_MEAN_C:
#   threshold value = mean of neighborhood area − C
# cv.THRESH_BINARY → binary output
# 11 → block size (size of neighborhood area, must be odd)
# 2 → constant C subtracted from the mean
th2 = cv.adaptiveThreshold(img, 255,cv.ADAPTIVE_THRESH_MEAN_C,cv.THRESH_BINARY,11, 2)

# Apply adaptive Gaussian thresholding
# cv.ADAPTIVE_THRESH_GAUSSIAN_C:
# threshold value = weighted sum (Gaussian) of neighborhood − C
# More robust to lighting variations than mean thresholding
th3 = cv.adaptiveThreshold(img, 255,cv.ADAPTIVE_THRESH_GAUSSIAN_C,cv.THRESH_BINARY,11, 2)

cv.imshow("Image", img)
cv.imshow("THRESH_BINARY", th1)
cv.imshow("ADAPTIVE_THRESH_MEAN_C", th2)
cv.imshow("ADAPTIVE_THRESH_GAUSSIAN_C", th3)
cv.waitKey(0)
cv.destroyAllWindows()
