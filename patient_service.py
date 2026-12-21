from service import process_report
from history_builder import build_patient_history


def process_patient(report_paths):

    report_summaries = []

    all_entities = []

    for report in report_paths:

        result = process_report(report)

        report_summaries.append(
            result["summary"]
        )

        all_entities.extend(
            result["entities"]
        )

    history_summary = build_patient_history(
        report_summaries
    )

    return {
        "history_summary": history_summary,
        "entities": list(set(all_entities))
    }