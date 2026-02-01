import cv2
import numpy as np

# Read the input image (road image)
img = cv2.imread('road.png')

# Convert the image from BGR to grayscale
# Hough Line detection works on single-channel images
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# cv2.Canny()
# WHAT IT DOES:
# Detects edges in the image using the Canny edge detection algorithm
# HOW IT IS USED HERE:
# Extracts strong edges (lane boundaries, road markings) for line detection
edges = cv2.Canny(gray, 50, 150, apertureSize=3)

# Display the edge-detected image
cv2.imshow('edges', edges)

# cv2.HoughLinesP() → Probabilistic Hough Transform
# WHAT IT DOES:
# Detects straight line segments instead of infinite lines

# PARAMETERS:
# edges           → input edge image
# 1               → rho resolution in pixels
# pi/180          → theta resolution in radians (1 degree)
# 100             → threshold (minimum votes needed to detect a line)
# minLineLength   → minimum length of a line segment to be accepted
# maxLineGap      → maximum allowed gap between two line segments to be merged

# HOW IT IS USED HERE:
# Detects lane-like straight line segments on the road
lines = cv2.HoughLinesP(edges,1,np.pi / 180,100,minLineLength=100,maxLineGap=10)

# Loop over all detected line segments
for line in lines:
    
    # Each line is represented by endpoints (x1, y1) and (x2, y2)
    x1, y1, x2, y2 = line[0]
    
    # Draw the detected line on the original image
    cv2.line(img,(x1, y1), (x2, y2), (0, 255, 0), 2)

# Show the final image with detected lines
cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
