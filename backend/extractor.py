import pdfplumber
import pytesseract
from PIL import Image

def extract_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text

def extract_image(file):
    img = Image.open(file)
    text = pytesseract.image_to_string(img)
    return text