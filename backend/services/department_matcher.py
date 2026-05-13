from backend.data.departments import DEPARTMENTS


def match_department(triage_level):

    suitable_departments = []

    # Find matching departments
    for dept in DEPARTMENTS:

        if triage_level in dept["accepted_triage_levels"]:
            suitable_departments.append(dept)

    # No departments found
    if not suitable_departments:

        return {
            "matched_department": None,
            "capacity_flag": True,
            "next_best_department": None,
            "estimated_wait_minutes": None
        }

    # Find first department with capacity
    for dept in suitable_departments:

        if dept["available_slots"] > 0:

            return {
                "matched_department": dept["name"],
                "capacity_flag": False,
                "next_best_department": None,
                "estimated_wait_minutes": dept["estimated_wait_minutes"]
            }

    # All departments full
    return {
        "matched_department": suitable_departments[0]["name"],
        "capacity_flag": True,
        "next_best_department": "Emergency Department",
        "estimated_wait_minutes": suitable_departments[0]["estimated_wait_minutes"]
    }