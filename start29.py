import numpy as np
import cv2 as cv

# Open video file (used for background subtraction)
cap = cv.VideoCapture('vtest.avi')

# Optional morphological kernel (used for noise removal)
# Creates an elliptical structuring element of size 3x3
'''kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (3, 3))'''

# Create Background Subtractor using MOG (Mixture of Gaussians)
# This model learns the background over time and detects moving objects
fgbg = cv.createBackgroundSubtractorMOG2(detectShadows=True)

# Alternative background subtraction methods (commented)
'''
fgbg = cv.bgsegm.BackgroundSubtractorGMG()
fgbg = cv.bgsegm.createBackgroundSubtractorMOG()
fgbg = cv.createBackgroundSubtractorKNN(detectShadows=True)
'''
# Process video frame-by-frame
while True:
    ret, frame = cap.read()

    # If no frame is returned (end of video), exit loop
    if frame is None:
        break

    # Apply background subtraction
    # Output is a binary mask:
    # White pixels → moving foreground
    # Black pixels → background
    fgmask = fgbg.apply(frame)

    # Optional morphological operation to remove noise
    # MORPH_OPEN = erosion followed by dilation
    # fgmask = cv.morphologyEx(fgmask, cv.MORPH_OPEN, kernel)

    # Show original frame
    cv.imshow('Frame', frame)

    # Show foreground mask
    cv.imshow('FG MASK Frame', fgmask)

    # Wait for 30 ms between frames
    keyboard = cv.waitKey(30)

    # Exit on 'q' key or ESC key
    if keyboard == ord('q') or keyboard == 27:
        break

# Release video file
cap.release()

# Close all OpenCV windows
cv.destroyAllWindows()
