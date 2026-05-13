from fastapi import APIRouter, HTTPException

from backend.data.report_store import REPORT_STORE

router = APIRouter()


@router.get("/report/{patient_id}")
def get_report(patient_id: str):

    report = REPORT_STORE.get(patient_id)

    if not report:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return report