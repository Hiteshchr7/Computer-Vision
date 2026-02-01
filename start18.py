import numpy as np
import cv2

# Read the input image containing different geometric shapes
img = cv2.imread('smarties.png')

# Convert the image from BGR color space to Grayscale
# Shape detection works better on single-channel (grayscale) images
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply binary thresholding
# Pixels with intensity > 240 become white (255)
# Pixels <= 240 become black (0)
# This separates shapes from the background
_, thresh = cv2.threshold(imgGray, 240, 255, cv2.THRESH_BINARY)

# Find contours in the thresholded image
# RETR_TREE retrieves all contours and their hierarchy
# CHAIN_APPROX_NONE stores all contour boundary points
contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)

# Show the original image
cv2.imshow("img", img)

# Loop through each detected contour
for contour in contours:

    # cv2.arcLength():
    # Computes the perimeter (total boundary length) of the contour
    # True indicates the contour is closed
    perimeter = cv2.arcLength(contour, True)

    # cv2.approxPolyDP():
    # Approximates a contour shape into a polygon
    # 0.01 * perimeter controls approximation accuracy
    # Smaller value → more vertices, larger value → fewer vertices
    approx = cv2.approxPolyDP(contour, 0.01 * perimeter, True)

    # Draw the approximated polygon contour on the image
    cv2.drawContours(img, [approx], 0, (0, 0, 0), 5)

    # approx.ravel():
    # Flattens the contour points into a 1D array
    # Used to easily extract x and y coordinates
    x = approx.ravel()[0]      # x-coordinate of first vertex
    y = approx.ravel()[1] - 5  # y-coordinate shifted upward for text placement

    # Identify the shape based on number of polygon vertices
    if len(approx) == 3:
        # Triangle has 3 vertices
        cv2.putText(
            img, "Triangle", (x, y),
            cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 0)
        )

    elif len(approx) == 4:
        # Square or Rectangle (both have 4 vertices)

        # cv2.boundingRect():
        # Returns x, y coordinates, width and height of bounding box
        x1, y1, w, h = cv2.boundingRect(approx)

        # Aspect ratio helps distinguish square vs rectangle
        aspectRatio = float(w) / h
        print(aspectRatio)

        if 0.95 <= aspectRatio <= 1.05:
            # Width ≈ Height → Square
            cv2.putText(
                img, "square", (x, y),
                cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 0)
            )
        else:
            # Width ≠ Height → Rectangle
            cv2.putText(
                img, "rectangle", (x, y),
                cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 0)
            )

    elif len(approx) == 5:
        # Pentagon has 5 vertices
        cv2.putText(
            img, "Pentagon", (x, y),
            cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 0)
        )

    elif len(approx) == 10:
        # Star-like shape usually approximates to ~10 vertices
        cv2.putText(
            img, "Star", (x, y),
            cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 0)
        )

    else:
        # Shapes with many vertices are classified as circles
        cv2.putText(
            img, "Circle", (x, y),
            cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 0)
        )

# Display the final image with detected shapes and labels
cv2.imshow("shapes", img)

# Wait until any key is pressed
cv2.waitKey(0)

# Close all OpenCV windows
cv2.destroyAllWindows()
