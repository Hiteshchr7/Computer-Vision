import cv2
import numpy as np

# Read the main image (color image in BGR format)
img = cv2.imread("messi.jpg")

# cvtColor()
# WHAT IT DOES:
# Converts an image from one color space to another
# HOW IT IS USED HERE:
# Converts the color image to grayscale because template matching
# works best and fastest on single-channel (grayscale) images
grey_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Read the template image (face of Messi) directly in grayscale
template = cv2.imread("barca.png", 0)

# template.shape gives (height, width)
# WHAT IT DOES:
# Extracts the width and height of the template
# HOW IT IS USED HERE:
# Needed to draw a rectangle of correct size around the matched region
h, w = template.shape 

# cv2.matchTemplate()
# WHAT IT DOES:
# Slides the template over the source image and compares them
# pixel-by-pixel using a matching method
#
# TM_CCORR_NORMED:
# - Computes correlation between image patch and template
# - Normalized output between 0 and 1
# - Higher value = better match

# HOW IT IS USED HERE:
# Finds regions in the grayscale image that look similar to the face template
res = cv2.matchTemplate(grey_img, template, cv2.TM_CCORR_NORMED)

# Print the result matrix (match score at every possible location)
print(res)

# Threshold value for strong match
# Only locations with match score ≥ 0.928 are considered valid matches
threshold = 0.96

# np.where()
# WHAT IT DOES:
# Returns indices where a condition is True
# HOW IT IS USED HERE:
# Finds all pixel locations in result matrix where match score ≥ threshold
loc = np.where(res >= threshold)
print(loc)

# zip(*loc[::-1])
# WHAT IT DOES:
# Converts separate x and y index arrays into (x, y) coordinate pairs
# HOW IT IS USED HERE:
# Iterates through all detected match locations
for pt in zip(*loc[::-1]):
    # cv2.rectangle()
    # WHAT IT DOES:
    # Draws a rectangle on the image
    # HOW IT IS USED HERE:
    # Draws a bounding box around detected template matches
    cv2.rectangle(img, pt, (pt[0] + w, pt[1] + h), (0, 0, 255), 2)
    #ARG_2-> Top-left corner(pt)
    # ARG_3-> Bottom-right corner(pt[0]+width, pt[1]+height)
    # ARG_4-> Color of rectangle (Red color (BGR))
    # ARG_5-> Thickness of rectangle border(2 pixels)
cv2.imshow("img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
