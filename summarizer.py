import requests

def simplify_report(text):
    """Return a placeholder or the original text for manual summarization."""
    if not text or len(text.strip()) == 0:
        return "No text extracted from the file. Please ensure it's a text-based PDF or provide a TXT file."
    if len(text) < 20:
        return "Report is too short to summarize. Please provide more details."

    # Hardcoded summaries for common medical terms
    summaries = {
        "hemoglobin": "Hemoglobin is a protein in red blood cells that carries oxygen. Low levels may indicate anemia.",
        "cholesterol": "Cholesterol is a fatty substance in your blood. High cholesterol can increase the risk of heart disease.",
        "glucose": "Glucose is a type of sugar in your blood. High glucose levels may indicate diabetes.",
        "anemia": "Anemia is a condition where you don't have enough healthy red blood cells to carry oxygen.",
        "diabetes": "Diabetes is a disease that occurs when your blood glucose is too high.",
        "hypertension": "Hypertension means high blood pressure, which can lead to heart problems if not managed.",
        "thyroid": "The thyroid is a gland that controls metabolism. Abnormal thyroid levels can affect energy and weight.",
        "platelets": "Platelets are blood cells that help with clotting. Low platelets can cause bleeding issues."
    }

    found = []
    for term in summaries:
        if term in text.lower():
            found.append(f"{term.capitalize()}: {summaries[term]}")

    if found:
        return "\n\n".join(found)
    else:
        return "No recognized medical terms found for summary.\n\n" + text

def generate_user_friendly_explanation(text):
    pass

def fetch_medical_explanation(term):
    pass

def extract_key_terms(text):
    pass
