import matplotlib.pylab as plt
import cv2
import numpy as np

# Read the image from disk (BGR format by default in OpenCV)
image = cv2.imread('road.png')

# Convert image from BGR to RGB (needed for correct colors in matplotlib)
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                # plt.imshow(image)  USED TO FIND ROI VERTICES
                # plt.show()
# Print image dimensions: (height, width, channels)
print(image.shape)

# Extract height and width of the image
height = image.shape[0]
width = image.shape[1]

# Define the vertices of the region of interest polygon
region_of_interest_vertices = [
    (0,height),   # Bottom-left corner
    (0, 500),    # 2nd point (adjust y-coordinate as needed) by seeing coordinates of image points using matplotlib(hover mouse on image)      
    (583, 269),  # 3rd point (adjust x and y as needed)
    (width, height) # Bottom-right corner
]

# Function to apply a region of interest mask
def region_of_interest(img, vertices):
    
    # Create a black mask with the same shape as the input image
    mask = np.zeros_like(img)

    # Number of color channels in the image (3 for RGB)
    channel_count = img.shape[2]

    # Color used to fill the polygon (white for all channels)
    match_mask_color = (255,) * channel_count

    # Fill the polygon defined by vertices with white color on the mask
    cv2.fillPoly(mask, vertices, match_mask_color)

    # Perform bitwise AND between the image and the mask
    # This keeps only the region inside the polygon
    masked_image = cv2.bitwise_and(img, mask)

    # Return the masked image
    return masked_image

# Apply the region of interest function
cropped_image = region_of_interest(
    image,
    np.array([region_of_interest_vertices], np.int32)
)

# Display the masked image using matplotlib
plt.imshow(cropped_image)
plt.show()
