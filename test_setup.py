import pandas as pd
import cv2
import pytesseract

print("Pandas Version:", pd.__version__)
print("OpenCV Version:", cv2.__version__)

# UNCOMMENT the line below and point to your Tesseract path if you are on Windows:
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

try:
    print("Tesseract Version:", pytesseract.get_tesseract_version())
    print("✅ Setup Successful!")
except Exception as e:
    print("❌ Tesseract not found. Check your installation path.")
