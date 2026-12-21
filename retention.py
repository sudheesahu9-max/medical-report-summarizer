from transformers import pipeline, AutoTokenizer

ner = pipeline(
    "ner",
    model="d4data/biomedical-ner-all",
    aggregation_strategy="simple"
)

tokenizer = AutoTokenizer.from_pretrained(
    "d4data/biomedical-ner-all"
)


def chunk_text(text, max_tokens=400):

    tokens = tokenizer.encode(
        text,
        add_special_tokens=False
    )

    chunks = []

    for i in range(0, len(tokens), max_tokens):

        chunk_tokens = tokens[i:i + max_tokens]

        chunk = tokenizer.decode(
            chunk_tokens,
            skip_special_tokens=True
        )

        chunks.append(chunk)

    return chunks


def extract_entities(text):

    chunks = chunk_text(text)

    entities = set()

    for chunk in chunks:

        results = ner(chunk)

        for entity in results:

            entities.add(
                entity["word"]
                .replace("#", "")
                .lower()
                .strip()
            )

    return entities


def medical_term_retention(original_text, summary):

    original_terms = extract_entities(original_text)

    summary_terms = extract_entities(summary)

    if len(original_terms) == 0:
        return 0

    retained_terms = original_terms.intersection(
        summary_terms
    )

    score = (
        len(retained_terms)
        / len(original_terms)
    ) * 100

    print(f"Original terms: {len(original_terms)}")
    print(f"Summary terms: {len(summary_terms)}")
    print(f"Retained terms: {len(retained_terms)}")

    return round(score, 2)