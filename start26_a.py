import cv2

# Load the pre-trained Haar Cascade model for face detection
# This XML file contains features trained on many face images
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Open the video file (can also be 0 for webcam)
cap = cv2.VideoCapture(0)

# Loop runs while the video is successfully opened
while cap.isOpened():

    # Read one frame from the video
    # ret -> True if frame is read correctly
    # img -> the actual image frame
    ret, img = cap.read()

    # Safety check: if frame is not read (end of video), break loop
    if not ret:
        break

    # Convert the frame from BGR to GRAY
    # Haar Cascade works on grayscale images (faster + simpler)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces in the grayscale image
    # detectMultiScale returns a list of rectangles (x, y, w, h)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,   # Image scale reduction at each step (smaller = more accurate, slower)
        minNeighbors=4     # Minimum neighbors to confirm a face (higher = fewer false positives)
    )

    # Loop over all detected faces
    for (x, y, w, h) in faces:
        # Draw a rectangle around each detected face
        # (x, y) -> top-left corner
        # (x+w, y+h) -> bottom-right corner
        cv2.rectangle(
            img,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),  # Blue color (BGR format)
            3             # Thickness of rectangle
        )

    # Display the processed frame with face rectangles
    cv2.imshow('img', img)

    # Wait for 1 ms and check if 'q' is pressed
    # If pressed, exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video file or webcam
cap.release()

# Close all OpenCV windows
cv2.destroyAllWindows()
