import cv2

img = cv2.imread("test.png", -1)   # means it's reading the image and processing it as pixels(DATA) as matrix.
                                  # 0 means the image we are reading is going to be processed as a grayscale image in 1 channel
                                  # it can also be 1 or -1 (1 means color image(all 3 channels) and -1 means unchanged image of what we gave it initially)

print(img)  # if correct image name is given in imread it will give the matrix of processed image else it will return none
cv2.imshow("image",img)     # it displays the image we generated in above step with the name we want to give it.
key = cv2.waitKey(0)        # used becaues imshow only shows the image for a ms time WAITKEY will wait for the image to disappear for given time inside it in ms
#here inside waitkey we have taken 0 so it will make 'THE WAIT TIME AFTER WHICH IMAGE DISAPPEARS' to be 'zero' i.e.image won't disappear by itself 
# key is the "key" to which we want to bind the function that will wait for image to disappear
if key == 28 :
    cv2.destroyAllWindows()    # destroys all open windows
elif key == ord("s") :
    cv2.imwrite("gs_test2.png",img)       # write/generate an image in the form of a file
    cv2.destroyAllWindows()
