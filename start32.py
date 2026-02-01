import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_core(img):
    return pytesseract.image_to_string(img)

img = cv2.imread('whatever.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.medianBlur(gray, 5)
thresh = cv2.threshold(gray, 0, 255,
                       cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

print(ocr_core(thresh))
