
from pdf2image import convert_from_path
from PIL import Image
import pytesseract
import os
import shutil
from dotenv import load_dotenv

# Load configuration from the .env file
load_dotenv()

# Read software paths from environment variables
TESSERACT_CMD = (
    os.getenv("TESSERACT_CMD") or shutil.which("tesseract")
)

POPPLER_PATH = os.getenv("POPPLER_PATH") or None

# Configure Tesseract if its location is available
if TESSERACT_CMD:
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD


def extract_text(file_path):

    file_path = os.fspath(file_path)

    if not os.path.isfile(file_path):
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":

        pages = convert_from_path(
            file_path,
            poppler_path=POPPLER_PATH
        )

        text = ""

        for page in pages:
            if not TESSERACT_CMD:
                raise RuntimeError(
                    "Tesseract OCR not found. "
                    "Configure TESSERACT_CMD in your .env file."
                )

            text += pytesseract.image_to_string(page)
            text += "\n"

        return text

    elif ext in [".png", ".jpg", ".jpeg"]:

        if not TESSERACT_CMD:
            raise RuntimeError(
                "Tesseract OCR not found. "
                "Configure TESSERACT_CMD in your .env file."
            )

        image = Image.open(file_path)

        return pytesseract.image_to_string(image)

    elif ext == ".txt":

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    else:

        raise ValueError("Unsupported file format")
