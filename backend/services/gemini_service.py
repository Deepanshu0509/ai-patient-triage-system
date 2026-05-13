import requests
import json

from backend.config.settings import settings


def get_triage_assessment(symptoms, medical_history_notes=None):

    symptoms_text = ", ".join(symptoms)

    prompt = f"""
You are a medical triage assistant.

Analyze the symptoms and return ONLY valid JSON.

Symptoms:
{symptoms_text}

Medical History:
{medical_history_notes}

Possible triage levels:
- EMERGENCY
- URGENT
- STANDARD
- SELF_CARE

Return JSON in this exact format:

{{
    "triage_level": "STANDARD",
    "confidence_score": 0.85,
    "reasoning": "Short medical reasoning"
}}
"""

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
        )

        response_json = response.json()

        print("OPENROUTER RESPONSE:", response_json)

        content = response_json["choices"][0]["message"]["content"]

        content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        parsed_response = json.loads(content)

        return parsed_response

    except Exception as e:

        print("OpenRouter Error:", str(e))

        return {
            "triage_level": "STANDARD",
            "confidence_score": 0.50,
            "reasoning": "Fallback response due to AI service unavailability"
        }