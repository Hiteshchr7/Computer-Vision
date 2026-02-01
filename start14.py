import cv2                            
import numpy as np                    
from matplotlib import pyplot as plt  

# Read the image in grayscale mode
# Edge detection works on single-channel images
img = cv2.imread("sudoku.png", cv2.IMREAD_GRAYSCALE)

# Apply Laplacian edge detection
# cv2.CV_64F allows negative values to be stored (edges have +ve and -ve gradients) here 64F means 64-bit float
# ksize=3 specifies a 3×3 Laplacian kernel
lap = cv2.Laplacian(img, cv2.CV_64F, ksize=3)
print(lap)

# Convert Laplacian result to absolute values (all values in matrix become positive)
# Then convert to unsigned 8-bit format for display (means to integers from 0 to 255 from float values)
lap = np.uint8(np.absolute(lap))
print(lap)

# Apply Sobel operator in the X direction
# (1, 0) means derivative in x-direction (detects vertical edges)
sobelX = cv2.Sobel(img, cv2.CV_64F, 1, 0)

# Apply Sobel operator in the Y direction
# (0, 1) means derivative in y-direction (detects horizontal edges)
sobelY = cv2.Sobel(img, cv2.CV_64F, 0, 1)

# Convert Sobel results to absolute values
# Then convert to uint8 for proper visualization
sobelX = np.uint8(np.absolute(sobelX))
sobelY = np.uint8(np.absolute(sobelY))

# Combine Sobel X and Sobel Y images
# bitwise OR merges vertical and horizontal edge information
sobelCombined = cv2.bitwise_or(sobelX, sobelY)

# Apply Canny edge detection
# 100 and 200 are the lower and upper thresholds for hysteresis (hysteresis means to track edges by suppressing weak edges not connected to strong edges)
canny = cv2.Canny(img, 100, 200) 

# Titles for each image
titles = ['image','Laplacian','sobelX','sobelY','sobelCombined','canny']

# List of images to display
images = [img, lap, sobelX, sobelY, sobelCombined, canny]

# Display images using Matplotlib
for i in range(6):
    plt.subplot(2, 3, i + 1)           # Select subplot position
    plt.imshow(images[i], 'gray')     # Display image in grayscale
    plt.title(titles[i])              # Set title
    plt.xticks([]), plt.yticks([])    # Hide axis tick values

# Show all plots
plt.show()
