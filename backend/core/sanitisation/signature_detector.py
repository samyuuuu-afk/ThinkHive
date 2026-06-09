import cv2
import numpy as np

def remove_signature_region(image_path: str, output_path: str) -> bool:
    """Detect and blank out likely signature regions."""
    img = cv2.imread(image_path)
    if img is None:
        return False
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        aspect = w / max(h, 1)
        if 2 < aspect < 10 and 20 < w < 300 and 10 < h < 80:
            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 255, 255), -1)
    cv2.imwrite(output_path, img)
    return True
