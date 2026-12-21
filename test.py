
from pathlib import Path
from patient_service import process_patient


# Ask the user to provide medical report paths
reports = []

print("Enter the paths of medical reports.")
print("Press Enter without typing anything when finished.\n")

while True:
    file_path = input("Report path: ").strip().strip('"')

    if not file_path:
        break

    if Path(file_path).is_file():
        reports.append(file_path)
        print("Report added successfully.")
    else:
        print("File not found. Please check the path.")


if not reports:
    print("No valid reports provided. Exiting.")

else:
    result = process_patient(reports)

    print("\n===== PATIENT HISTORY =====\n")
    print(result["history_summary"])

    print("\n===== MEDICAL ENTITIES =====\n")

    for entity in result["entities"]:
        print(entity)
