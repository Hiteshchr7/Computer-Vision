import cv2                            
import numpy as np                    
from matplotlib import pyplot as plt  

img = cv2.imread('lena.jpg')

# Convert image from BGR to RGB
# Required because Matplotlib displays images in RGB format
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Create a 5×5 averaging kernel for 2D convolution
# Each element has equal weight and the sum of all values = 1
kernel = np.ones((5, 5), np.float32) / 25 

# Apply 2D convolution using the custom kernel
# -1 means output image has the same depth as the input image
dst = cv2.filter2D(img, -1, kernel)

# Diff between cv2.blur and cv2.filter2D with averaging kernel: cv2.blur() applies a predefined mean filter, whereas cv2.filter2D() allows applying any user-defined convolution kernel(we can even change weights inside kernel in filter2D but not in cv2.blur it's a fixed matrix of 1's). 

# Apply simple averaging blur
# Each pixel is replaced by the average of its 5×5 neighborhood
blur = cv2.blur(img, (5, 5))

# Apply Gaussian blur
# Uses a Gaussian kernel which gives more weight to central pixels
# 0 lets OpenCV automatically calculate the standard deviation (sigma)
gblur = cv2.GaussianBlur(img, (5, 5), 0)

# Apply median blur
# Each pixel is replaced by the median of the neighborhood
# Very effective for removing salt-and-pepper noise
median = cv2.medianBlur(img, 5)

# Apply bilateral filtering
# Smooths the image while preserving edges
# 9 → diameter of pixel neighborhood
# 75 → sigmaColor (color difference threshold)
# 75 → sigmaSpace (spatial distance threshold)
bilateralFilter = cv2.bilateralFilter(img, 9, 75, 75)

# Titles for display
titles = ['image','2D Convolution','blur','GaussianBlur','median','bilateralFilter']

# List of images to be displayed
images = [img, dst, blur, gblur, median, bilateralFilter]

# Display images in a 2×3 grid using Matplotlib
for i in range(6):
    plt.subplot(2, 3, i + 1)           # Select subplot position
    plt.imshow(images[i])              # Display image
    plt.title(titles[i])               # Set title
    plt.xticks([]), plt.yticks([])     # Hide axis ticks

# Show all images
plt.show()
