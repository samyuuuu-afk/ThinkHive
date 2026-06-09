from PIL import Image
import pytesseract

def extract_ocr(image_path: str) -> str:
    img = Image.open(image_path)
    return pytesseract.image_to_string(img)
