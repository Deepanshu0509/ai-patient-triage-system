def detect_red_flags(age: int, symptoms: list):

    normalized_symptoms = [symptom.lower() for symptom in symptoms]

    red_flags = []
    triage_level = None

    # Cardiac Risk
    if (
        "chest pain" in normalized_symptoms
        and "shortness of breath" in normalized_symptoms
    ):
        red_flags.append("CARDIAC_EVENT_RISK")
        triage_level = "EMERGENCY"

    # Stroke Risk
    stroke_symptoms = {
        "face drooping",
        "arm weakness",
        "speech difficulty"
    }

    if stroke_symptoms.issubset(set(normalized_symptoms)):
        red_flags.append("STROKE_RISK")
        triage_level = "EMERGENCY"

    # Pediatric High Fever
    if (
        age < 12
        and "fever" in normalized_symptoms
    ):
        red_flags.append("PEDIATRIC_HIGH_FEVER")

        if triage_level != "EMERGENCY":
            triage_level = "URGENT"

    return {
        "red_flags": red_flags,
        "triage_level": triage_level
    }