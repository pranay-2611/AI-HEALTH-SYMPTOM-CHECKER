from datetime import datetime

def generate_report(symptoms, disease, confidence, precautions):
    report = f"""
AI Health Symptom Checker Report
Generated On: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Entered Symptoms:
{symptoms}

Possible Health Condition:
{disease}

Confidence Score:
{confidence}%

Precautions:
1. {precautions[0]}
2. {precautions[1]}
3. {precautions[2]}

AI Recommendation:
Drink plenty of water, take proper rest, avoid self-medication,
and consult a healthcare professional if symptoms continue.

Disclaimer:
This project is only for educational purposes.
It is not a replacement for professional medical advice.
"""
    return report