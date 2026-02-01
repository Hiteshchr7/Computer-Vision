import cv2                              
import numpy as np                    
from matplotlib import pyplot as plt
"""A mask is a single-channel image (usually binary) where pixel values decide
whether the corresponding pixel in another image is used or ignored."""   

# Read the image in grayscale mode
# cv2.IMREAD_GRAYSCALE loads the image as a single-channel image/ we can also use '0' instead
img = cv2.imread('smarties.png', cv2.IMREAD_GRAYSCALE)

# Apply binary inverse thresholding to create a mask
# Pixel value > 220 → set to 0 (black)
# Pixel value ≤ 220 → set to 255 (white)
# This helps isolate the objects (smarties) from the background
_, mask = cv2.threshold(img, 220, 255, cv2.THRESH_BINARY_INV)

# Create a 5×5 kernel (structuring element) of ones
# Used for morphological operations
kernel = np.ones((5, 5), np.uint8)

# Dilation operation
# Expands white regions (foreground) in the image
# iterations=2 increases the amount of dilation
dilation = cv2.dilate(mask, kernel, iterations=2)

# Erosion operation
# Shrinks white regions (foreground) in the image
erosion = cv2.erode(mask, kernel, iterations=1)

# Opening operation (erosion followed by dilation)
# Removes small noise from the foreground
opening = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

# Closing operation (dilation followed by erosion)
# Fills small holes inside foreground objects
closing = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

# Morphological gradient
# Difference between dilation and erosion
# Highlights the boundaries of objects
mg = cv2.morphologyEx(mask, cv2.MORPH_GRADIENT, kernel)

# Top-hat transformation
# Difference between the input image and its opening
# Useful for extracting small bright features from the image
th = cv2.morphologyEx(mask, cv2.MORPH_TOPHAT, kernel)

# Titles for each displayed image
titles = ['image','mask','dilation','erosion','opening','closing','mg','th']

# List of images to be displayed
images = [img, mask, dilation, erosion, opening, closing, mg, th]

# Display all images in a 2×4 grid using Matplotlib
for i in range(8):
    plt.subplot(2, 4, i + 1)           # Select subplot position
    plt.imshow(images[i], 'gray')     # Display image in grayscale
    plt.title(titles[i])              # Set title for each subplot
    plt.xticks([]), plt.yticks([])    # Hide axis tick values

# Show the final figure containing all images
plt.show()
