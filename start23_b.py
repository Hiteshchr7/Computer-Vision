import matplotlib.pylab as plt
import cv2
import numpy as np


# -------------------------------
# Function: Region of Interest
# -------------------------------
def region_of_interest(img, vertices):
    # Create a black mask of the same shape as the input image
    mask = np.zeros_like(img)

    # Since this is a grayscale image, a single value (255) is enough
    # White area (255) will be kept, black area (0) will be removed
    match_mask_color = 255

    # Fill the polygon defined by 'vertices' with white color on the mask
    cv2.fillPoly(mask, vertices, match_mask_color)

    # Apply mask to the image using bitwise AND
    # Only the region inside the polygon remains
    masked_image = cv2.bitwise_and(img, mask)

    return masked_image


# -------------------------------
# Function: Draw detected lines
# -------------------------------
def draw_the_lines(img, lines):
    # Make a copy of the original image
    img = np.copy(img)

    # Create a blank image (same height & width, 3 channels)
    blank_image = np.zeros((img.shape[0], img.shape[1], 3), dtype=np.uint8)

    # Loop over all detected lines
    for line in lines:
        for x1, y1, x2, y2 in line:
            # Draw each line on the blank image
            cv2.line(blank_image,(x1, y1),(x2, y2),(0, 255, 0),thickness=2) # Green color

    # Overlay the line image on top of the original image
    img = cv2.addWeighted(img, 0.8, blank_image, 1, 0.0) #

    return img


# -------------------------------
# Main code starts here
# -------------------------------

# Read the road image
image = cv2.imread('road.png')

# Convert from BGR (OpenCV default) to RGB (for matplotlib)
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Print image shape: (height, width, channels)
print(image.shape)

# Extract height and width
height = image.shape[0]
width = image.shape[1]

region_of_interest_vertices = [
    (0,height),   # Bottom-left corner
    (0, 500),    # 2nd point (adjust y-coordinate as needed) by seeing coordinates of image points using matplotlib(hover mouse on image)      
    (583, 269),  # 3rd point (adjust x and y as needed)
    (width, height) # Bottom-right corner
]


# Convert image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

# Apply Canny edge detection
canny_image = cv2.Canny(gray_image, 100, 200)

# Crop the edges image using ROI
cropped_image = region_of_interest(
    canny_image,
    np.array([region_of_interest_vertices], np.int32)
)

# Detect lines using Probabilistic Hough Transform
lines = cv2.HoughLinesP(cropped_image,rho=6,theta=np.pi / 180,threshold=160,
                        lines=np.array([]),minLineLength=40,maxLineGap=25)

# Draw detected lines on the original image
image_with_lines = draw_the_lines(image, lines)

# Display final result
plt.imshow(image_with_lines)
plt.show()
