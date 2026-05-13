from fastapi import APIRouter
from uuid import uuid4

from backend.models.triage_models import TriageRequest
from backend.services.red_flag_engine import detect_red_flags
from backend.services.gemini_service import get_triage_assessment
from backend.services.department_matcher import match_department

from backend.data.report_store import REPORT_STORE

router = APIRouter()


@router.post("/triage")
def create_triage(request: TriageRequest):

    # Step 1: Red Flag Detection
    red_flag_result = detect_red_flags(
        age=request.age,
        symptoms=request.symptoms
    )

    # Step 2: Rule Engine Override
    if red_flag_result["triage_level"]:

        triage_level = red_flag_result["triage_level"]

        ai_result = {
            "confidence_score": 1.0,
            "reasoning": "Critical red-flag symptoms detected"
        }

        source = "RULE_ENGINE"

    else:

        ai_result = get_triage_assessment(
            symptoms=request.symptoms,
            medical_history_notes=request.medical_history_notes
        )

        triage_level = ai_result["triage_level"]

        source = "GEMINI"

    # Step 3: Department Matching
    department_result = match_department(triage_level)

    # Step 4: Generate Patient ID
    patient_id = str(uuid4())

    # Step 5: Final Report
    final_report = {
        "patient_id": patient_id,
        "patient_name": request.patient_name,
        "triage_level": triage_level,
        "confidence_score": ai_result["confidence_score"],
        "reasoning": ai_result["reasoning"],
        "red_flags": red_flag_result["red_flags"],
        "matched_department": department_result["matched_department"],
        "capacity_flag": department_result["capacity_flag"],
        "next_best_department": department_result["next_best_department"],
        "estimated_wait_minutes": department_result["estimated_wait_minutes"],
        "source": source
    }

    # Step 6: Store Report
    REPORT_STORE[patient_id] = final_report

    return final_report