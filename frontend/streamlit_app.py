# Frontend Streamlit application
import streamlit as st
import requests

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Patient Triage System",
    layout="centered"
)

st.title("🏥 AI Patient Triage System")

st.markdown("Enter patient details for triage assessment.")

# Patient Form
with st.form("triage_form"):

    patient_name = st.text_input("Patient Name")

    age = st.number_input(
        "Age",
        min_value=0,
        max_value=120,
        step=1
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    symptoms_input = st.text_area(
        "Symptoms (comma separated)",
        placeholder="e.g. chest pain, shortness of breath"
    )

    medical_history = st.text_area(
        "Medical History Notes (optional)"
    )

    submit_button = st.form_submit_button("Submit Triage Assessment")


# Form Submission
if submit_button:

    symptoms = [
        symptom.strip()
        for symptom in symptoms_input.split(",")
        if symptom.strip()
    ]

    payload = {
        "patient_name": patient_name,
        "age": age,
        "gender": gender,
        "symptoms": symptoms,
        "medical_history_notes": medical_history
    }

    try:

        response = requests.post(
            f"{API_BASE_URL}/triage",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Triage Assessment Completed")

            st.subheader("🩺 Assessment Result")

            st.write(f"### Patient ID")
            st.code(result["patient_id"])

            st.write(f"### Triage Level")
            st.error(result["triage_level"])

            st.write(f"### Confidence Score")
            st.write(result["confidence_score"])

            st.write(f"### Reasoning")
            st.info(result["reasoning"])

            st.write(f"### Matched Department")
            st.success(result["matched_department"])

            st.write(f"### Estimated Wait Time")
            st.write(f"{result['estimated_wait_minutes']} minutes")

            st.write(f"### Capacity Flag")
            st.write(result["capacity_flag"])

            if result["next_best_department"]:
                st.warning(
                    f"Next Best Department: "
                    f"{result['next_best_department']}"
                )

            if result["red_flags"]:

                st.write("### 🚨 Red Flags")

                for flag in result["red_flags"]:
                    st.error(flag)

            st.write(f"### Assessment Source")
            st.write(result["source"])

        else:

            st.error(f"API Error: {response.text}")

    except Exception as e:

        st.error(f"Connection Error: {str(e)}")


st.divider()

st.header("📄 Retrieve Existing Report")

search_patient_id = st.text_input(
    "Enter Patient ID"
)

if st.button("Get Report"):

    try:

        response = requests.get(
            f"{API_BASE_URL}/report/{search_patient_id}"
        )

        if response.status_code == 200:

            report = response.json()

            st.success("Report Found")

            st.subheader("Stored Triage Report")

            st.write(f"### Patient Name")
            st.write(report["patient_name"])

            st.write(f"### Triage Level")
            st.error(report["triage_level"])

            st.write(f"### Confidence Score")
            st.write(report["confidence_score"])

            st.write(f"### Reasoning")
            st.info(report["reasoning"])

            st.write(f"### Matched Department")
            st.success(report["matched_department"])

            st.write(f"### Estimated Wait Time")
            st.write(f"{report['estimated_wait_minutes']} minutes")

            st.write(f"### Capacity Flag")
            st.write(report["capacity_flag"])

            if report["next_best_department"]:

                st.warning(
                    f"Next Best Department: "
                    f"{report['next_best_department']}"
                )

            if report["red_flags"]:

                st.write("### 🚨 Red Flags")

                for flag in report["red_flags"]:
                    st.error(flag)

            st.write(f"### Assessment Source")
            st.write(report["source"])

        else:

            st.error("Report not found")

    except Exception as e:

        st.error(f"Connection Error: {str(e)}")