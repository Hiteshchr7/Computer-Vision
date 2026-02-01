import cv2  # Import OpenCV library
import numpy as np  # Import NumPy for numerical operations

img1 = np.zeros((250, 500, 3), np.uint8)  # Create a black image of size 250x500 with 3 color channels
img1 = cv2.rectangle(img1, (200, 0), (300, 100), (255, 255, 255), -1)  # Draw a white filled rectangle on img1

img2 = np.zeros((250, 500, 3), np.uint8)  # Create a black image of size 250x500 with 3 color channels
img2 = cv2.rectangle(img2, (250, 0), (500, 250), (255, 255, 255), -1)  # Draw a white filled rectangle on img2

# img3 = cv2.imread("itachi.png")  # Read an external image from file
# img3 = cv2.resize(img3, (500, 250))  # width=500, height=250 to match img1

bitAnd = cv2.bitwise_and(img2, img1)  # Perform bitwise AND between img2 and img1
bitOr = cv2.bitwise_or(img2, img1)  # Perform bitwise OR between img2 and img1
bitXor = cv2.bitwise_xor(img1, img2)  # Perform bitwise XOR between img1 and img2
bitNot1 = cv2.bitwise_not(img1)  # Perform bitwise NOT (invert colors) on img1
bitNot2 = cv2.bitwise_not(img2)  # Perform bitwise NOT (invert colors) on img2

cv2.imshow("img1", img1)  # Display img1 in a window
cv2.imshow("img2", img2)  # Display img2 in a window
cv2.imshow('bitAnd', bitAnd)  # Display result of bitwise AND
cv2.imshow('bitOr', bitOr)  # Display result of bitwise OR
cv2.imshow('bitXor', bitXor)  # Display result of bitwise XOR
cv2.imshow('bitNot1', bitNot1)  # Display inverted img1
cv2.imshow('bitNot2', bitNot2)  # Display inverted img2

cv2.waitKey(0)  # Wait indefinitely until a key is pressed
cv2.destroyAllWindows()  # Close all OpenCV windows
