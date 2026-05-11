import cv2
import pytesseract
from PIL import Image

# 🔴 SET YOUR TESSERACT PATH (change if different)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# 🔴 GIVE YOUR IMAGE PATH
image_path = r"C:\Users\Admin\Downloads\sample.jpg.jpg"

# Read image
img = cv2.imread(image_path)

# Check if image loaded
if img is None:
    print("❌ Image not found. Check path properly.")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply threshold (improves text clarity)
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

# Optional: remove noise
thresh = cv2.medianBlur(thresh, 3)

# OCR configuration
custom_config = r'--oem 3 --psm 6'

# Extract text
text = pytesseract.image_to_string(thresh, config=custom_config)

print("✅ Detected Text:\n")
print(text)