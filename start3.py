import cv2
import datetime
cap = cv2.VideoCapture(0)   # open webcam
fourcc = cv2.VideoWriter_fourcc(*"XVID")  # sets up the codec (compressor) for the video (XVID codec for .avi format) XVID is the compressing algorithm that gives vid in .avi format
cap.set(3,1280) #used to REQUEST to change a specific property's value(prop may or may not change depending on value we want to change it to.)
cap.set(4,720) # here arg1 i.e. 3,4 in .set() method corresponds to cv2.CAP_PROP_FRAME_WIDTH and cv2.CAP_PROP_FRAME_HEIGHT resp. and other PROPERTY ID's are also assigned numerical values for convenience
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) # gives width (in pixels) of captured frames
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))# gives height (in pixels) of captured frames
out = cv2.VideoWriter("output.avi", fourcc, 30.0, (width,height)) 
# creates a VideoWriter object to save frames into 'output.avi' at 30 FPS with given resolution
print(width,height)
while (cap.isOpened()):             # loop runs as long as the webcam is open
    val, frame = cap.read()         # reads a frame; val=True if successful
    if val:
        out.write(frame)            # writes the original colored frame to output file
        show_vid_height_width = f"Width:{cap.get(3)} Height:{cap.get(4)}"
        dattime = str(datetime.datetime.now())
        frame =cv2.putText(frame,dattime,(10,50),cv2.FONT_HERSHEY_COMPLEX,1.0,(30,255,255),2,cv2.LINE_AA)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)   # converts the frame to grayscale
        cv2.imshow("Original", frame)   # displays the original video
        cv2.imshow("Gray", gray)   # displays the grayscale video
        if cv2.waitKey(1) & 0xFF == ord("q"):   # exits the loop if 'q' is pressed
            break
    else:
        break

cap.release()   # releases the webcam
out.release()   # closes the output video file
cv2.destroyAllWindows()   # closes all OpenCV windows

