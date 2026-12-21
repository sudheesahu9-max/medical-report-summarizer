from summarizer import summarize_text


def build_patient_history(report_summaries):

    combined_text = " ".join(report_summaries)

    history_summary = summarize_text(combined_text)

    return history_summary