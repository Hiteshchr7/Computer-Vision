import cv2
import numpy as np

# Open video file (can also be webcam by using 0)
cap_vid = cv2.VideoCapture("vtest.avi")

# Read first two frames from the video
# Motion is detected by comparing consecutive frames
ret, frame1 = cap_vid.read()
ret, frame2 = cap_vid.read()

# Loop until video is opened and frames are available
while cap_vid.isOpened():

    # Compute absolute difference between two consecutive frames
    # This highlights regions where motion has occurred
    dif = cv2.absdiff(frame1, frame2)

    # Convert the difference image to grayscale
    # Easier to process a single channel image
    gray = cv2.cvtColor(dif, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian blur to reduce noise and small fluctuations
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Apply binary thresholding
    # Pixels with intensity > 20 become white (255), others black (0)
    _, thresh = cv2.threshold(blur, 20, 255, cv2.THRESH_BINARY)

    # Dilate the thresholded image
    # This fills gaps and enlarges moving regions
    dilated = cv2.dilate(thresh, None, iterations=3)

    # Find contours from the dilated image
    # Contours represent detected moving objects
    contours, _ = cv2.findContours(
        dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
    )

    # Loop through each detected contour
    for contour in contours:

        # Ignore small contours (noise)
        if cv2.contourArea(contour) < 900:
            continue

        """ # Calculate the perimeter (arc length) of the contour
        # True means the contour is closed
        perimeter = cv2.arcLength(contour, True)

        # epsilon controls the approximation accuracy
        # Smaller epsilon → shape closer to original contour
        # Larger epsilon → more simplified polygon
        epsilon = 0.02 * perimeter

        # Approximate the contour shape to a polygon
        # This reduces the number of points while preserving shape
        approx = cv2.approxPolyDP(contour, epsilon, True)

        # Draw the approximated polygon on the frame
        cv2.drawContours(frame1, [approx], -1, (0, 255, 0), 2)"""

        # Get bounding box coordinates for the contour
        (x, y, w, h) = cv2.boundingRect(contour)

        # Draw rectangle around detected moving object
        cv2.rectangle(frame1, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Display movement status on the frame
        cv2.putText(frame1,"Status: Movement", (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255),3)

    # Display the processed video frame
    cv2.imshow("feed", frame1)

    # Update frames for next iteration
    frame1 = frame2
    ret, frame2 = cap_vid.read()

    # Break loop if no more frames are available
    if not ret:
        break

    # Exit when ESC key is pressed
    if cv2.waitKey(40) == 27:
        break
cap_vid.release()
cv2.destroyAllWindows()
