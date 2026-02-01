import numpy as np  # Import NumPy library for numerical operations (not strictly needed here)
import cv2 as cv    # Import OpenCV library with alias 'cv'

def nothing(x):    # Callback function for trackbars (does something whenever the trackbar is moved)
    pass    # Print the current trackbar value to the console

# Create a window named 'image' where the trackbars and image will be shown
cv.namedWindow('image')

# Create a trackbar named 'CP' in the 'image' window with range 10 to 400 and callback 'nothing'
cv.createTrackbar('CP', 'image', 10, 400, nothing)

# Create a switch trackbar to toggle between color and gray
switch = 'color/gray'
cv.createTrackbar(switch, 'image', 0, 1, nothing)

# Start an infinite loop to continuously update the image
while(1):
    img = cv.imread('itachi.png')  # Read the image file in each loop iteration
    pos = cv.getTrackbarPos('CP', 'image')  # Get the current position of the 'CP' trackbar
    font = cv.FONT_HERSHEY_SIMPLEX  # Choose a font for text on the image
    # Overlay the trackbar value as text on the image at position (50,150), font size 6, red color, thickness 10
    cv.putText(img, str(pos), (50, 150), font, 6, (0, 0, 255), 10)

    k = cv.waitKey(1) & 0xFF  # Wait 1 ms for a key press; mask ensures compatibility with 64-bit systems
    if k == 27:  # If the 'Esc' key is pressed
        break   # Exit the loop

    s = cv.getTrackbarPos(switch, 'image')  # Get the current value of the color/gray switch

    if s == 0:  # If switch is 0 (color mode)
        pass  # Do nothing, keep image in color
    else:       # If switch is 1 (gray mode)
       img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)  # Convert image to grayscale

    img = cv.imshow('image', img)  # Show the updated image in the window

# Close all OpenCV windows and release resources
cv.destroyAllWindows()
