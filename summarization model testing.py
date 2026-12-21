from transformers import pipeline
import time
import pandas as pd

reports = [
    """
   Patient Information

Age: 58 years
Gender: Male
Visit Type: Routine Follow-up

Clinical History

The patient is a known case of Type 2 Diabetes Mellitus diagnosed 8 years ago and essential hypertension diagnosed 10 years ago. He presents for routine follow-up and medication review. The patient reports occasional fatigue and increased thirst over the last two months. He denies chest pain, shortness of breath, dizziness, or episodes of hypoglycemia.

Current Medications

Metformin 1000 mg twice daily
Glimepiride 2 mg once daily
Telmisartan 40 mg once daily
Atorvastatin 20 mg at bedtime

Physical Examination

Blood Pressure: 148/92 mmHg
Pulse: 78 bpm
Temperature: 98.4°F
Weight: 84 kg
BMI: 29.1 kg/m²

No pedal edema noted. Cardiovascular and respiratory examinations were unremarkable. Foot examination revealed intact sensation with no ulcers or skin breakdown.
Laboratory Findings

HbA1c: 8.2%
Fasting Blood Glucose: 172 mg/dL
Postprandial Blood Glucose: 258 mg/dL
Serum Creatinine: 1.0 mg/dL
eGFR: 88 mL/min/1.73m²
Total Cholesterol: 196 mg/dL
LDL Cholesterol: 118 mg/dL
HDL Cholesterol: 42 mg/dL
Triglycerides: 184 mg/dL

Assessment

The patient's diabetes remains inadequately controlled as evidenced by elevated HbA1c and blood glucose levels. Blood pressure is above target. Renal function remains preserved. Dyslipidemia is partially controlled.

Plan

Continue current antihypertensive therapy and increase focus on dietary modifications and exercise. Consider escalation of diabetic therapy if glycemic targets are not achieved within 3 months. Repeat HbA1c and lipid profile at next follow-up. Patient advised regarding weight reduction and home blood pressure monitoring.
    """,

    """
    Patient Information

Age: 42 years
Gender: Female
Chief Complaint: Fever, cough, and shortness of breath

History of Present Illness

The patient reports a 6-day history of productive cough associated with yellowish sputum, fever up to 102°F, generalized weakness, and mild shortness of breath. Symptoms progressively worsened despite over-the-counter medications. No recent travel history. No known exposure to tuberculosis.

Past Medical History

No significant chronic illnesses.

Physical Examination

Temperature: 101.8°F
Blood Pressure: 122/78 mmHg
Heart Rate: 102 bpm
Respiratory Rate: 24/min
Oxygen Saturation: 93% on room air

Chest examination revealed crackles over the right lower lung field with reduced air entry. No wheezing noted.

Laboratory Investigations

WBC Count: 14,800/µL
Neutrophils: 82%
Hemoglobin: 12.8 g/dL
Platelets: 280,000/µL
CRP: 74 mg/L

Imaging

Chest X-ray demonstrated patchy consolidation involving the right lower lobe consistent with bacterial pneumonia. No pleural effusion observed.

Hospital Course

The patient was admitted for intravenous antibiotics and supportive treatment. Received IV ceftriaxone and azithromycin. Supplemental oxygen administered for 24 hours. Clinical improvement noted over the next 72 hours with resolution of fever and improved oxygen saturation.
Discharge Plan

Transitioned to oral antibiotics for completion of a 7-day course. Advised adequate hydration and follow-up chest imaging in 6 weeks. Patient instructed to seek medical attention if symptoms worsen.

Final Diagnosis

Community-acquired bacterial pneumonia involving the right lower lobe.
    """,

    """
    Patient Information

Age: 23 years
Gender: Male

Chief Complaint

Right lower abdominal pain for 18 hours.

History

The patient presented with sudden onset abdominal pain initially around the umbilical region, later localizing to the right iliac fossa. Associated symptoms included nausea, two episodes of vomiting, and loss of appetite. No prior similar episodes.

Examination

Temperature: 100.2°F
Pulse: 96 bpm
Blood Pressure: 118/74 mmHg

Tenderness noted in the right lower quadrant with guarding. Positive rebound tenderness and Rovsing's sign.

Laboratory Results
WBC Count: 15,200/µL
Neutrophils: 86%
CRP: 48 mg/L

Imaging

Ultrasound revealed a non-compressible tubular structure measuring 9 mm in diameter in the right iliac fossa with surrounding inflammatory changes suggestive of acute appendicitis.

Treatment

The patient underwent laparoscopic appendectomy under general anesthesia. Intraoperative findings revealed an inflamed but non-perforated appendix. Procedure was completed without complications.

Postoperative Course

The patient remained hemodynamically stable. Oral intake resumed on postoperative day one. Pain controlled with oral analgesics. No wound complications observed.

Histopathology

Acute suppurative appendicitis confirmed. No evidence of malignancy.
Discharge Summary

Discharged on postoperative day two with instructions for wound care, activity restrictions, and follow-up after one week. Prognosis excellent.
    """,

    """
   Patient Information

Age: 67 years
Gender: Female

Medical History

Long-standing hypertension and Type 2 diabetes mellitus. Referred for evaluation of declining kidney function.

Symptoms

Reports increasing fatigue, mild ankle swelling, and decreased exercise tolerance over six months. No urinary burning or hematuria.

Physical Examination

Blood Pressure: 156/88 mmHg
Pulse: 74 bpm
Weight: 71 kg

Mild bilateral pedal edema present. Cardiovascular examination otherwise normal.
Laboratory Findings

Serum Creatinine: 2.1 mg/dL
Blood Urea Nitrogen: 48 mg/dL
eGFR: 28 mL/min/1.73m²
Potassium: 5.1 mmol/L
Hemoglobin: 10.2 g/dL
Urine Albumin-Creatinine Ratio: 540 mg/g

Ultrasound Findings

Both kidneys mildly reduced in size with increased cortical echogenicity. No hydronephrosis.

Assessment

Findings consistent with Stage 4 Chronic Kidney Disease likely secondary to diabetic nephropathy and hypertensive nephrosclerosis. Associated anemia of chronic disease noted.

Management Plan

Optimize blood pressure control, continue renal-protective therapy, monitor electrolytes, and educate regarding low-sodium and moderate-protein diet. Nephrology follow-up arranged. Discussed future renal replacement therapy options should disease progress.

    """,

    """
   Patient Information

Age: 61 years
Gender: Male

Chief Complaint

Intermittent chest discomfort during exertion for the past three months.

History of Present Illness

The patient reports pressure-like chest pain occurring during brisk walking and resolving with rest within 5–10 minutes. Symptoms have become more frequent over the last month. Risk factors include smoking history, hypertension, hyperlipidemia, and family history of heart disease.

Physical Examination

Blood Pressure: 144/86 mmHg
Heart Rate: 76 bpm
Oxygen Saturation: 98%

No signs of heart failure. Cardiac auscultation normal.
Diagnostic Tests

ECG demonstrated nonspecific ST-segment changes. Echocardiogram revealed preserved left ventricular ejection fraction of 58% with no significant valvular abnormalities.

Exercise stress testing showed inducible ischemic changes at moderate workload.

Coronary angiography demonstrated:

80% stenosis in proximal left anterior descending artery
60% stenosis in right coronary artery
Mild disease in circumflex artery

Diagnosis

Stable ischemic heart disease with significant coronary artery disease.
Treatment

Successful percutaneous coronary intervention performed with drug-eluting stent placement in the left anterior descending artery.

Discharge Medications

Aspirin 75 mg daily
Clopidogrel 75 mg daily
Rosuvastatin 20 mg daily
Metoprolol 50 mg daily

Follow-up Recommendations

Smoking cessation strongly advised. Cardiac rehabilitation recommended. Follow-up scheduled in four weeks with repeat lipid profile and blood pressure assessment.
    """
]

models = [
    "facebook/bart-large-cnn",
    "google/pegasus-xsum",
    "Falconsai/medical_summarization"
]

medical_keywords = [
    "diabetes", "hypertension", "pneumonia", "appendicitis",
    "creatinine", "HbA1c", "eGFR", "coronary", "ischemia",
    "glucose", "infection", "stent"
]
results = []

for model_name in models:

    print("\n" + "=" * 70)
    print(f"MODEL: {model_name}")
    print("=" * 70)

    summarizer = pipeline(
        "summarization",
        model=model_name
    )

    for i, report in enumerate(reports, start=1):

        start = time.time()

        summary = summarizer(
            report,
            max_length=50,
            min_length=10,
            do_sample=False
        )

        end = time.time()

        summary_text = summary[0]["summary_text"]

        time_taken = end-start

        compression_ratio = len(summary_text) / len(report)

        retention_score = sum(
            1 for word in medical_keywords
            if word.lower() in summary_text.lower()
        )

        results.append({
            "model": model_name,
            "report_id": i,
            "summary": summary_text,
            "time_sec": round(time_taken, 2),
            "compression_ratio": round(compression_ratio, 3),
            "medical_term_score": retention_score
        })
        print(f"\nREPORT {i}")
        print("Summary:", summary_text)
        print(f"Time: {time_taken:.2f}s")
        print(f"Compression: {compression_ratio:.3f}")
        print(f"Medical Score: {retention_score}")
df = pd.DataFrame(results)
df.to_csv("medical_summarization_results.csv", index=False)

print("\nDONE: Results saved to medical_summarization_results.csv")
print (df)