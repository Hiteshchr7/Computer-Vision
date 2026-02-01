import cv2

img = cv2.imread("itachi.png")
img2 = cv2.imread("test.png")
print(img.shape) #returns a tuple of number of rows, columns, and channels
print(img.size) #returns Total number of elements in matrix i.e. rows*col*channels, not the total no. of pixels i.e. rows*col
print(img.dtype) #returns Image datatype is obtained
print(cv2.split(img))
b,g,r = cv2.split(img) #Splits a multi-channel array into several single-channel arrays.
cv2.imshow("blue", r)
cv2.merge((b,g,r)) #Merges several arrays(generally of image) to make a single multi-channel array.

# Extract region (y1:y2, x1:x2)i.e. our ROI(region of interest)
itachi = img[125:603, 472:796] # numpy indexing works as img[rows(y), columns(x)] i.e. rows from 125 to 603 and columns from 472 to 796
cv2.imshow("itachi", itachi)
# Paste it elsewhere (make sure region sizes match i.e y2-y1(height of the image during copying to different location), x2-x1=(width of the image during copying to diff loc))
img[139:617,984:1310] = itachi
# for line 14 (y3:y4 , x3:x4)  (y2-y1 must be equal to y4-y3 and x4-x3 == x2-x1 else we will get an valueerror)
"""note : here 1310-984 = 326 !=  796-472 but actual length of pic is 1308 so 1310-984 actually becomes 1308-984 = 324 so
   it doesn't throw any error here (jai ho numpy ke autocorrection ki)"""

#resize the image
img = cv2.resize(img,(736, 700))   # this function  resizes the image to provided height and width
img2 =cv2.resize(img2,(736, 700))   
# dst means destination
dst = cv2.add(img, img2) #Calculates the per-element sum of two arrays or an array and a scalar.
#dst = cv2.addWeighted(img, .6, img2, .4, 0) #Calculates the weighted sum of two arrays. where .6(alpha) and .4(beta) are weights and 0(gamma) is scalar added to each sum 
cv2.imshow("image", dst)
cv2.waitKey(0)
cv2.destroyAllWindows()