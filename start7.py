import numpy as np  
import cv2     

def nothing(x):    # Define a callback function for trackbar events
    print(x)       # Print the current value of the trackbar whenever it changes

# Create a black image of size 300x512 with 3 color channels (BGR)
img = np.zeros((300, 512, 3), np.uint8)


# Create a window named 'image' where the trackbars and image will appear
cv2.namedWindow('image')


# Create trackbars for Blue, Green, Red color channels (0 to 255) in the 'image' window
cv2.createTrackbar('B', 'image', 0, 255, nothing)
cv2.createTrackbar('G', 'image', 0, 255, print)
cv2.createTrackbar('R', 'image', 0, 255, print)

# Create a switch trackbar to turn the color on/off (0 = OFF, 1 = ON)
switch = '0 : OFF\n 1 : ON'
cv2.createTrackbar(switch, 'image', 0, 1, print)

# Start an infinite loop to update the image in real-time
while(1):
    cv2.imshow('image', img)  # Display the image in the 'image' window
    k = cv2.waitKey(1) & 0xFF  # Wait 1 ms for a key press; mask for 64-bit systems
    if k == 27:               # If 'Esc' key is pressed
        break                 # Exit the loop

    # Get current positions of all trackbars
    b = cv2.getTrackbarPos('B', 'image')  # Get Blue channel value
    g = cv2.getTrackbarPos('G', 'image')  # Get Green channel value
    r = cv2.getTrackbarPos('R', 'image')  # Get Red channel value
    s = cv2.getTrackbarPos(switch, 'image')  # Get switch value (0 or 1)

    # If switch is OFF, set the whole image to black
    if s == 0:
       img[:] = 0
    else:  # If switch is ON, set the image color to the current BGR values
       img[:] = [b, g, r]

# Destroy all OpenCV windows and release resources
cv2.destroyAllWindows()

