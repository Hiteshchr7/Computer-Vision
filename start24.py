import cv2
import numpy as np

# -------------------------------
# Apply Region of Interest (ROI)
# -------------------------------
def region_of_interest(img, vertices):
    """
    Keeps only the region inside the polygon defined by vertices.
    Everything else is masked out.
    """
    mask = np.zeros_like(img)
    cv2.fillPoly(mask, vertices, 255)
    masked_image = cv2.bitwise_and(img, mask)
    return masked_image


# -------------------------------
# Draw detected lines on image
# -------------------------------
def draw_the_lines(img, lines):
    """
    Draws Hough-detected lines on a transparent layer
    and overlays it on the original image.
    """
    line_img = np.zeros_like(img)

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(line_img, (x1, y1), (x2, y2),
                     (0, 255, 0), thickness=8)

    # Merge original image and line image
    combined = cv2.addWeighted(img, 0.8, line_img, 1, 0)
    return combined


# -------------------------------
# Process each frame
# -------------------------------
def process(frame):
    """
    Full pipeline:
    1. Grayscale
    2. Canny edge detection
    3. Region of Interest
    4. Hough Line detection
    5. Draw lines
    """
    height, width = frame.shape[:2]

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Edge detection
    edges = cv2.Canny(gray, 100, 120)

    # Define triangular ROI
    roi_vertices = np.array([[
        (0, height),
        (width // 2, height // 2 +100),
        (width, height)
    ]], dtype=np.int32)

    # Mask edges
    cropped_edges = region_of_interest(edges, roi_vertices)

    # Detect lines using Probabilistic Hough Transform
    lines = cv2.HoughLinesP(
        cropped_edges,
        rho=2,
        theta=np.pi / 180,
        threshold=50,
        minLineLength=40,
        maxLineGap=100
    )

    # Draw lines on original frame
    output = draw_the_lines(frame, lines)
    return output


# -------------------------------
# Video processing loop
# -------------------------------
cap = cv2.VideoCapture('test.mp4')

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    final_frame = process(frame)

    # SINGLE OUTPUT WINDOW
    cv2.imshow("Lane Detection", final_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
