import cv2 as cv  # Import OpenCV library with alias 'cv'
import numpy as np  # Import NumPy library (not strictly needed here)

img = cv.imread('test.png', 0)  # Read the image in grayscale mode (0 flag)

# Apply different thresholding techniques:
# '_' stores the returned threshold value which we don't need

_, th1 = cv.threshold(img, 50, 255, cv.THRESH_BINARY)  # Pixels >50 set to 255, others set to 0 (binary)
_, th2 = cv.threshold(img, 200, 255, cv.THRESH_BINARY_INV)  # Pixels >200 set to 0, others set to 255 (inverse binary)
_, th3 = cv.threshold(img, 127, 255, cv.THRESH_TRUNC)  # Pixels >127 set to 127, others unchanged (truncate)
_, th4 = cv.threshold(img, 127, 255, cv.THRESH_TOZERO)  # Pixels >127 unchanged, pixels <=127 set to 0
_, th5 = cv.threshold(img, 127, 255, cv.THRESH_TOZERO_INV)  # Pixels >127 set to 0, pixels <=127 unchanged

# Display the original image
cv.imshow("Image", img)
# Display thresholded images
cv.imshow("th1", th1)  # Binary threshold
cv.imshow("th2", th2)  # Inverse binary threshold
cv.imshow("th3", th3)  # Truncate threshold
cv.imshow("th4", th4)  # To zero threshold
cv.imshow("th5", th5)  # To zero inverse threshold

cv.waitKey(0)  # Wait indefinitely until a key is pressed
cv.destroyAllWindows()  # Close all OpenCV windows
