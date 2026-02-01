import numpy as np
import cv2 as cv

# Open the video file
cap = cv.VideoCapture('slow_traffic_small.mp4')

# Read the first frame from the video
ret, frame = cap.read()

# ---------------- INITIAL TRACKING WINDOW ----------------
# Define initial position (x, y) and size (width, height)
# This is the object you want to track in the first frame
x, y, width, height = 300, 200, 100, 50
track_window = (x, y, width, height)

# ---------------- ROI (Region of Interest) ----------------
# Extract the region of interest from the first frame
roi = frame[y:y+height, x:x+width]

# Convert ROI from BGR to HSV color space
# HSV is better for color-based tracking
hsv_roi = cv.cvtColor(roi, cv.COLOR_BGR2HSV)

# Create a mask to remove low-light pixels
# Keeps only pixels within this HSV range
mask = cv.inRange(
    hsv_roi,
    np.array((0., 60., 32.)),
    np.array((180., 255., 255))
)

# Calculate histogram of the Hue channel (channel 0)
# This histogram represents the color distribution of the object
roi_hist = cv.calcHist(
    [hsv_roi],     # image
    [0],           # channel: Hue
    mask,          # mask
    [180],         # number of bins
    [0, 180]       # Hue range
)

# Normalize histogram to range [0, 255]
# Required for back-projection
cv.normalize(roi_hist, roi_hist, 0, 255, cv.NORM_MINMAX)

# ---------------- TERMINATION CRITERIA ----------------
# Stop CamShift when:
# 1) movement is less than 1 pixel (EPS)
# OR
# 2) 10 iterations are completed
term_crit = (
    cv.TERM_CRITERIA_EPS | cv.TERM_CRITERIA_COUNT,
    10,
    1
)

# Show the selected ROI
cv.imshow('roi', roi)

# ---------------- TRACKING LOOP ----------------
while True:
    ret, frame = cap.read()
    if ret is True:

        # Convert current frame to HSV
        hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

        # ---------------- BACK PROJECTION ----------------
        # Finds pixels in the current frame that match the ROI histogram
        # Output is a grayscale probability map
        dst = cv.calcBackProject(
            [hsv],         # input image
            [0],           # Hue channel
            roi_hist,      # object histogram
            [0, 180],      # Hue range
            1              # scale factor
        )

        # ---------------- CAMSHIFT ----------------
        # CamShift = Continuously Adaptive Mean Shift
        # Returns:
        # ret  → rotated rectangle (center, size, angle)
        # track_window → updated bounding rectangle
        ret, track_window = cv.CamShift(dst, track_window, term_crit)

        # ---------------- DRAW TRACKING RESULT ----------------
        # Convert rotated rectangle into 4 corner points
        pts = cv.boxPoints(ret)

        # Convert floating points to integers
        pts = np.int64(pts)

        # Draw rotated bounding box on the frame
        final_image = cv.polylines(
            frame,
            [pts],
            True,
            (0, 255, 0),
            2
        )

        # Display back projection result
        cv.imshow('dst', dst)

        # Display final tracked object
        cv.imshow('final_image', final_image)

        # Exit on ESC key
        k = cv.waitKey(30) & 0xff
        if k == 27:
            break
    else:
        break

# Release video and close windows
cap.release()
cv.destroyAllWindows()
