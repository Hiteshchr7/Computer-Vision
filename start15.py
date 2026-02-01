import cv2                          # Import OpenCV for image processing
import numpy as np                 # Import NumPy for numerical operations

# Read the original image (loaded in BGR format by default)
img = cv2.imread("lena.jpg")

# Create a copy of the original image
# This will be used to build the Gaussian pyramid
layer = img.copy()

# List to store all levels of the Gaussian pyramid(gaussian pyramid means a series of images, each reduced in resolution(resolution means width x height) compared to the previous one)
gaussian_pyramid_list = [layer]

# Build Gaussian pyramid (image size reduces at each level)
for i in range(6):
    # Reduce image size by half using Gaussian smoothing and downsampling
    layer = cv2.pyrDown(layer)
    
    # Store the reduced image in the Gaussian pyramid list
    gaussian_pyramid_list.append(layer)
    
    # Optional: display each Gaussian pyramid level
    # cv2.imshow(str(i), layer)

# Select the smallest (top-most) level of the Gaussian pyramid
layer = gaussian_pyramid_list[5]

# Display the highest level of the Gaussian pyramid
cv2.imshow('upper level Gaussian Pyramid', layer)

# Initialize Laplacian pyramid list with the smallest Gaussian level
laplacian_pyramid_list = [layer]

# Build Laplacian pyramid from Gaussian pyramid
for i in range(5, 0, -1):
    # Upsample the current Gaussian level
    gaussian_extended = cv2.pyrUp(gaussian_pyramid_list[i]) # Upsample to previous level size
    
    # Subtract the upsampled image from the previous Gaussian level
    # This extracts edge and detail information
    laplacian = cv2.subtract(gaussian_pyramid_list[i - 1], gaussian_extended) # Create Laplacian level
    
    # Display the Laplacian pyramid level
    cv2.imshow(str(i), laplacian)

cv2.imshow("Original image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
