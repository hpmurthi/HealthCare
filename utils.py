import PyPDF2
import pytesseract
from PIL import Image
import io
import cv2
import numpy as np

def parse_pdf(file):
    """Extract text from PDF file."""
    try:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        return f"Error extracting text from PDF: {str(e)}"

def parse_txt(file):
    """Read text from TXT file."""
    return file.read().decode("utf-8")

def preprocess_text(text):
    """Basic preprocessing: remove extra spaces, etc."""
    return " ".join(text.split())

def parse_image(file):
    """Extract text from image file using OCR."""
    try:
        image = Image.open(file).convert('RGB')
        # Convert to OpenCV format
        open_cv_image = np.array(image)
        # Convert RGB to BGR
        open_cv_image = open_cv_image[:, :, ::-1].copy()
        # Optional: preprocess image for better OCR (grayscale, thresholding)
        gray = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        text = pytesseract.image_to_string(thresh)
        return text.strip()
    except Exception as e:
        return f"Error extracting text from image: {str(e)}"
