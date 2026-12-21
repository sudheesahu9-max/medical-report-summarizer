from transformers import pipeline, AutoTokenizer

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

tokenizer = AutoTokenizer.from_pretrained(
    "facebook/bart-large-cnn"
)


def chunk_text(text, max_tokens=450, overlap=50):

    tokens = tokenizer.encode(
        text,
        add_special_tokens=False
    )

    chunks = []
    start=0

    while start < len(tokens):

        end = start + max_tokens

        chunk_tokens = tokens[start:end]

        chunk = tokenizer.decode(
            chunk_tokens,
            skip_special_tokens=True
        )

        chunks.append(chunk)

        start += (
            max_tokens - overlap
        )

    return chunks


def summarize_text(text):

    chunks = chunk_text(text)

    print(f"Chunks: {len(chunks)}")

    summaries = []

    for i, chunk in enumerate(chunks):

        print(f"Summarizing chunk {i+1}/{len(chunks)}")

        result = summarizer(
            chunk,
            max_length=120,
            min_length=40,
            truncation=True,
            do_sample=False
        )

        summaries.append(
            result[0]["summary_text"]
        )

    final_summary = " ".join(summaries)

    return final_summary