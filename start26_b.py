import cv2

# Load Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Load Haar Cascade for eye detection (trained to also detect eyeglasses)
eye_cascade = cv2.CascadeClassifier('haarcascade_eye_tree_eyeglasses.xml')

# Open video file (use 0 for webcam)
cap = cv2.VideoCapture(0)

# Loop while video is open
while cap.isOpened():

    # Read one frame from video
    ret, img = cap.read()

    # If frame is not read properly (end of video), exit loop
    if not ret:
        break

    # Convert frame to grayscale (required for Haar Cascade)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces in the grayscale image
    # Returns list of (x, y, w, h)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=4
    )

    # Loop over each detected face
    for (x, y, w, h) in faces:

        # Draw rectangle around detected face
        cv2.rectangle(
            img,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),   # Blue rectangle
            3
        )

        # ----- ROI (Region of Interest) -----

        # Crop the face area from grayscale image
        roi_gray = gray[y:y + h, x:x + w]

        # Crop the same face area from color image
        roi_color = img[y:y + h, x:x + w]

        # Detect eyes ONLY inside the face region
        eyes = eye_cascade.detectMultiScale(roi_gray)

        # Loop over detected eyes
        for (ex, ey, ew, eh) in eyes:

            # Draw rectangle around each eye
            # Coordinates are relative to the face ROI
            cv2.rectangle(
                roi_color,
                (ex, ey),
                (ex + ew, ey + eh),
                (0, 255, 0),  # Green rectangle
                5
            )

    # Show final frame with face & eye detections
    cv2.imshow('img', img)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release video resource
cap.release()

# Close all OpenCV windows
cv2.destroyAllWindows()
