import numpy as np
import cv2 as cv

cap = cv.VideoCapture('slow_traffic_small.mp4')
ret, frame = cap.read()

# This rectangle should tightly cover the object you want to track
x, y, width, height = 300, 200, 100, 50
track_window = (x, y, width, height)

# Extract Region Of Interest (ROI) from the first frame
# This ROI is the object we want to track
roi = frame[y:y+height, x:x+width]

# Convert ROI from BGR to HSV color space
# HSV is used because color tracking is more stable than BGR in hsv
hsv_roi = cv.cvtColor(roi, cv.COLOR_BGR2HSV)

# Create a mask to ignore low-saturation / low-brightness pixels
# This helps remove shadows and noise
mask = cv.inRange(
    hsv_roi,
    np.array((0., 60., 32.)),      # lower HSV bound
    np.array((180., 255., 255.))   # upper HSV bound
)

# Calculate histogram of the Hue channel (channel 0)
# Histogram represents the color distribution of the object
roi_hist = cv.calcHist(
    [hsv_roi],    # input image
    [0],          # channel index (Hue)
    mask,         # apply mask
    [180],        # number of bins(histrogram size)
    [0, 180]      # Hue range : it defines the range of pixel values
)
# Normalize histogram values to range [0, 255]
# Needed for stable comparison during back projection
a =cv.normalize(roi_hist, roi_hist, 0, 255, cv.NORM_MINMAX)

# Termination criteria for MeanShift
# Stop if:
# 1) 10 iterations completed OR
# 2) movement is less than 1 pixel
term_crit = (cv.TERM_CRITERIA_EPS | cv.TERM_CRITERIA_COUNT, 10, 1)

cv.imshow('roi', roi)

# Start processing video frame-by-frame
while True:
    ret, frame = cap.read()
    if ret:

        # Convert current frame to HSV
        hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

        # Back projection:
        # For each pixel, check how well it matches ROI histogram
        # Bright pixels → likely part of the tracked object
        dst = cv.calcBackProject(
            [hsv],       # input image
            [0],         # Hue channel
            roi_hist,    # object histogram
            [0, 180],    # Hue range
            1            # scale factor
        )

        # Apply MeanShift algorithm
        # Shifts tracking window to the region of highest probability
        ret, track_window = cv.meanShift(
            dst,
            track_window,
            term_crit
        )

        # Draw updated tracking window
        x, y, w, h = track_window
        final_image = cv.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            255,
            3
        )

        # Show back projection result
        cv.imshow('dst', dst)

        # Show tracked object
        cv.imshow('final_image', final_image)

        # Exit on ESC key
        k = cv.waitKey(30) & 0xff
        if k == 27:
            break
    else:
        break
