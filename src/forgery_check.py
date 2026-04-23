import cv2
import pytesseract

def scan_license(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return "Error: File not found."
    
    # OCR Analysis
    text = pytesseract.image_to_string(img)
    
    # Forensic Analysis (Simple Edge Detection)
    # If an image is forged, edges around the photo are often "too sharp" or "messy"
    edges = cv2.Canny(img, 100, 200)
    edge_count = edges.sum() 

    return {
        "text_found": text.strip(),
        "edge_complexity": edge_count,
        "status": "Scanning Complete"
    }

if __name__ == "__main__":
    result = scan_license('data/licenses/sample1.jpg')
    print(result)