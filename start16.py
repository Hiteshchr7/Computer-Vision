import cv2                        
import numpy as np                

apple = cv2.imread('apple.jpg')
orange = cv2.imread('orange.jpg')

print(apple.shape)
print(orange.shape)

# Simple horizontal stacking (without pyramid blending)
# Left half of apple + right half of orange
apple_orange = np.hstack((apple[:, :256], orange[:, 256:]))

# ---------------- GAUSSIAN PYRAMID FOR APPLE ----------------

# Make a copy of the apple image
apple_copy = apple.copy()

# List to store Gaussian pyramid levels of apple
gp_apple = [apple_copy]

# Build Gaussian pyramid by repeated downsampling
for i in range(6):
    apple_copy = cv2.pyrDown(apple_copy)
    gp_apple.append(apple_copy)

# ---------------- GAUSSIAN PYRAMID FOR ORANGE ----------------

# Make a copy of the orange image
orange_copy = orange.copy()

# List to store Gaussian pyramid levels of orange
gp_orange = [orange_copy]

# Build Gaussian pyramid by repeated downsampling
for i in range(6):
    orange_copy = cv2.pyrDown(orange_copy)
    gp_orange.append(orange_copy)

# ---------------- LAPLACIAN PYRAMID FOR APPLE ----------------

# Start from the smallest Gaussian level
apple_copy = gp_apple[5]

# List to store Laplacian pyramid levels of apple
lp_apple = [apple_copy]

# Build Laplacian pyramid
for i in range(5, 0, -1):
    # Upsample the current Gaussian level
    gaussian_expanded = cv2.pyrUp(gp_apple[i])
    
    # Subtract the upsampled image from the previous Gaussian level to get the Laplacian (detail image)
    laplacian = cv2.subtract(gp_apple[i - 1], gaussian_expanded)
    
    # Store the Laplacian level
    lp_apple.append(laplacian)

# ---------------- LAPLACIAN PYRAMID FOR ORANGE ----------------

# Start from the smallest Gaussian level
orange_copy = gp_orange[5]

# List to store Laplacian pyramid levels of orange
lp_orange = [orange_copy]

# Build Laplacian pyramid
for i in range(5, 0, -1):
    # Upsample the current Gaussian level
    gaussian_expanded = cv2.pyrUp(gp_orange[i])
    
    # Subtract to get the Laplacian (detail image)
    laplacian = cv2.subtract(gp_orange[i - 1], gaussian_expanded)
    
    # Store the Laplacian level
    lp_orange.append(laplacian)

# ---------------- BLEND APPLE & ORANGE AT EACH PYRAMID LEVEL ----------------

apple_orange_pyramid = []
n = 0

# Combine left half of apple and right half of orange at each level
for apple_lap, orange_lap in zip(lp_apple, lp_orange):
    n += 1
    # Get image dimensions
    rows, cols, ch = apple_lap.shape
    
    # Horizontally stack half apple and half orange
    laplacian = np.hstack((apple_lap[:,0:int(cols/2)], orange_lap[:,int(cols/2):]))
    
    # Store blended Laplacian level
    apple_orange_pyramid.append(laplacian)

# ---------------- RECONSTRUCT FINAL BLENDED IMAGE ----------------

# Start reconstruction from smallest level
apple_orange_reconstruct = apple_orange_pyramid[0]

# Reconstruct image by expanding and adding Laplacian levels
for i in range(1, 6):
    apple_orange_reconstruct = cv2.pyrUp(apple_orange_reconstruct)
    apple_orange_reconstruct = cv2.add(
        apple_orange_pyramid[i],
        apple_orange_reconstruct
    )

# ---------------- DISPLAY RESULTS ----------------

cv2.imshow("apple", apple)                            # Original apple image
cv2.imshow("orange", orange)                          # Original orange image
cv2.imshow("apple_orange", apple_orange)              # Simple half-and-half image
cv2.imshow("apple_orange_reconstruct", apple_orange_reconstruct)  # Blended result

# Wait until a key is pressed
cv2.waitKey(0)

# Close all OpenCV windows
cv2.destroyAllWindows()
