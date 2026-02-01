import numpy as np
import cv2

#events = [i for i in dir(cv2) if 'EVENT' in  i]     # List all mouse events in OpenCV
#print(events)

'''What each argument means:
Argument|	 Meaning
event	|    Type of mouse event
x, y	|    Mouse position (pixel coordinates)
flags	|    Special keys pressed (Shift, Ctrl, etc.)
param	|    Extra data you pass (optional)'''
def click_event(event, x, y, flags, param): 
    if event == cv2.EVENT_LBUTTONDOWN:             # if left button of mouse is clicked 
        print(x,', ' ,y)
        font = cv2.FONT_HERSHEY_SIMPLEX
        strXY = str(x) + ', '+ str(y)
        cv2.putText(img, strXY, (x, y), font, .5, (255, 255, 0), 1)
        cv2.imshow('image', img)
    if event == cv2.EVENT_RBUTTONDOWN:             # if right button of mouse is clicked
        blue = img[y, x, 0]                     #we are taking y as 1st index as y corresponds to row for opencv and for any image/numpy image first argument is row then column/x value of opencv
        green = img[y, x, 1]                    #OpenCV mouse callback gives:x → horizontal coordinate (column) | y → vertical coordinate (row)
        red = img[y, x, 2]                      #But NumPy image indexing is:img[row, column]  → img[y, x]
        '''OpenCV mouse coordinates are (x, y), but NumPy image indexing is (row, col) → img[y, x], not img[x, y].'''
        font = cv2.FONT_HERSHEY_SIMPLEX
        strBGR = str(blue) + ', '+ str(green)+ ', '+ str(red)
        cv2.putText(img, strBGR, (x, y), font, .5, (0, 255, 255), 1)
        cv2.imshow('image', img)

#img = np.zeros((512, 512, 3), np.uint8)
img = cv2.imread('itachi.png',1)
print(img)
cv2.imshow('image', img)
cv2.setMouseCallback('image', click_event)  #method that lets us detect and respond to mouse actions (click, move, drag) inside an OpenCV window.

cv2.waitKey(0)
cv2.destroyAllWindows()
