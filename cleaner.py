import re


def clean_text(text):

    # Remove page numbers
    text = re.sub(
        r"Page\s+\d+\s+of\s+\d+",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove multiple spaces/newlines
    text = re.sub(r"\s+", " ", text)

    # Remove separator lines
    text = re.sub(r"[-_=]{4,}", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", " ", text)

    # Remove email addresses
    text = re.sub(
        r"\S+@\S+",
        " ",
        text
    )

    # Remove common OCR garbage
    text = re.sub(
        r"\bwoe\b|\b22222+\b",
        " ",
        text,
        flags=re.IGNORECASE
    )


    # Remove phone numbers
    text = re.sub(
        r"\b\d{10,}\b",
        " ",
        text
    )

    # Remove excessive special characters
    text = re.sub(
        r"[^\w\s\.,:%()/\-]",
        " ",
        text
    )

    # Remove report metadata (keep medical content)
    metadata_patterns = [

        r"Name\s*:\s*.*?(?=Lab\s*No|Test Report|$)",

        r"Lab\s*No\.?\s*:\s*\S+",

        r"Gender\s*:\s*\w+",

        r"Collected\s*:.*?(?=Reported|$)",

        r"Reported\s*:.*?(?=A\/c|$)",

        r"National Reference Laboratory",

        r"Customer Care",

        r"exclusive jurisdiction",

        r"medico legal purposes"
    ]

    for pattern in metadata_patterns:

        text = re.sub(
            pattern,
            " ",
            text,
            flags=re.IGNORECASE
        )
    # Remove repeated spaces again
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()