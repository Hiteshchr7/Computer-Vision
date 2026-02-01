import cv2
import numpy as np

# Read the input image
img = cv2.imread('sudoku.png')

# Convert the image to grayscale
# Hough transform works on single-channel images
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# cv2.Canny()
# WHAT IT DOES:
# Detects edges in the image using Canny edge detection
# HOW IT IS USED HERE:
# Extracts edges so straight lines can be detected
edges = cv2.Canny(gray, 50, 150, apertureSize=3)

# Show detected edges
cv2.imshow('edges', edges)

# cv2.HoughLines()
# WHAT IT DOES:
# Detects straight lines using Hough Transform
# Returns lines in (rho, theta) form
#
# PARAMETERS:
# edges        → binary edge image
# 1            → rho resolution (1 pixel)
# pi/180       → theta resolution (1 degree)
# 200          → minimum number of votes to consider a line
lines = cv2.HoughLines(edges, 1, np.pi / 180, 200)
print(lines, len(lines))
print()
print("",lines[0])
# Loop over each detected line
for line in lines:
    
    # Each line is represented as (rho, theta)
    rho, theta = line[0]

    # Convert polar coordinates (rho, theta) to Cartesian form
    a = np.cos(theta)
    b = np.sin(theta)

    # (x0, y0) is the closest point on the line to the origin (0,0)
    x0 = a * rho
    y0 = b * rho

    # We now find two points far apart on the same line
    # This is done so we can draw the line across the image

    # x1, y1 is one point on the line
    x1 = int(x0 + 1000 * (-b))
    y1 = int(y0 + 1000 * (a))

    # x2, y2 is another point on the line (opposite direction)
    x2 = int(x0 - 1000 * (-b))
    y2 = int(y0 - 1000 * (a))

    # Draw the line on the original image
    cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)

cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
