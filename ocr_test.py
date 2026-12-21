
from pathlib import Path
from ocr import extract_text

# Ask for the medical report location
file_path = input("Enter the medical report PDF path: ").strip().strip('"')

# Check whether the file exists
if not Path(file_path).is_file():
    raise FileNotFoundError(f"Report not found: {file_path}")

# Extract text using our OCR module
text = extract_text(file_path)

# Display results
print("\nPages and text extraction completed.")
print("Extracted characters:", len(text))

print("\n===== OCR OUTPUT (FIRST 1000 CHARACTERS) =====\n")
print(text[:1000])
