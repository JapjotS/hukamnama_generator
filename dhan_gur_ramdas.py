import os
import pytesseract
from PIL import Image
import fitz  # this is the PyMuPDF library
import random


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
os.environ["TESSDATA_PREFIX"] = r"C:\Program Files\Tesseract-OCR\tessdata"

pdf_path = r"sggs.pdf"
doc = fitz.open(pdf_path)

# Random Ang
page_num = random.randint(1, 1430)
pix = doc.load_page(page_num).get_pixmap(dpi=300)
image_path = f"C:\\CODING\\hukamnama_page_{page_num+1}.png"
pix.save(image_path)

# OCR
text = pytesseract.image_to_string(Image.open(image_path), lang='pan')
lines = [line.strip() for line in text.splitlines() if line.strip()]

# Keywords for starting and ending
start_keywords = [
    "ਸਲੋਕ", "ਮਹਲਾ", "ਸਲੋਕ ਮਹਲਾ", "ਸਲੋਕਮਹਲਾ", "ਸਲੋਕ ਮ੦ਲਾ", "ਮਃ", 
    "ਧਨਾਸਰੀ", "ਗਉੜੀ", "ਸੂਹੀ", "ਰਾਗ", "ਸਲੋਕ ਮਃ", "ਸਲੋਕਮਃ"
]

end_keywords = ["ਮਹਲਾ", "ਰਾਗ", "ਸਲੋਕ ਮਹਲਾ", "ਸੂਹੀ ਮਹਲਾ", "ਧਨਾਸਰੀ ਮਹਲਾ"]

# Extract Hukamnama
hukamnama = []
capture = False

for line in lines:
    if not capture:
        if any(key.replace(" ", "") in line.replace(" ", "") for key in start_keywords):
            # This if statement checks if the current line contains any of the start keywords
            # If it does, it indicates the beginning of a new Hukamnama section
            capture = True
            hukamnama.append(line)
    else:
        if any(key in line for key in end_keywords) and len(hukamnama) > 1:
            break
        hukamnama.append(line)

# Show result

hukamnama_text = "\n".join(hukamnama).strip()
if hukamnama_text:
    print(f"\n📖 ਆਜ ਦਾ ਹੁਕਮਨਾਮਾ (ਅੰਗ {page_num + 1}):")
    print("🔸" * 40)
    print(hukamnama_text)
    print("🔸" * 40)
