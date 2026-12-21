import time
from ocr import extract_text
from cleaner import clean_text
from summarizer import summarize_text
from entity_extractor import extract_medical_entities


def process_report(file_path):

    start = time.time()

    text = extract_text(file_path)

    cleaned_text = clean_text(text)

    summary = summarize_text(cleaned_text)

    entities = extract_medical_entities(cleaned_text)

    total_time = round (time.time() - start, 2)

    return {
        "summary": summary,
        "entities": entities,
        "processing_time": total_time
    }