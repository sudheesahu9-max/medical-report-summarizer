from transformers import pipeline

ner = pipeline(
    "ner",
    model="d4data/biomedical-ner-all",
    aggregation_strategy="simple"
)

def chunk_text(text, chunk_size=350):

    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):

        chunks.append(
            " ".join(
                words[i:i + chunk_size]
            )
        )

    return chunks

def extract_medical_entities(text):

    chunks = chunk_text(text)

    all_entities = []

    for chunk in chunks:

        try:

            entities = ner(chunk)

            all_entities.extend(
                entities
            )

        except Exception:
            pass


    unique_entities = set()
    for entity in all_entities:

        entity_text = (
            entity["word"]
            .replace("#", "")
            .strip()
            .lower()
        )

        if entity["score"] < 0.85:
            continue

        if len(entity_text) < 3:
            continue

        unique_entities.add(entity_text)

    return sorted(list(unique_entities))