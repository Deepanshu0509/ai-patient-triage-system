# AI Patient Triage & Care Routing System

An AI-powered healthcare triage prototype built using:

- FastAPI
- Streamlit
- OpenRouter LLM Integration
- Rule-based Red Flag Detection

## Features

- Emergency red-flag detection
- AI-assisted triage assessment
- Department routing
- Capacity handling
- Report retrieval
- Streamlit UI

## Tech Stack

- FastAPI
- Streamlit
- Python
- OpenRouter API

# Setup

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate virtual environment:

```bash
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks execution:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again.

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Backend

```bash
python -m uvicorn backend.app:app --reload
```

## Run Frontend

```bash
python -m streamlit run frontend/streamlit_app.py
```