import json
from services.ai_service import AIService


class ResumeParser:

    def __init__(self):
        self.ai = AIService()

    def parse_resume(self, resume_text: str):

        prompt = f"""
You are an expert HR recruiter and resume parser.

Analyze the resume carefully.

Extract ONLY the information available in the resume.

If a field is missing, return null or an empty list.

Return ONLY valid JSON.

JSON format:

{{
    "name": "",
    "email": "",
    "phone": "",
    "linkedin": "",
    "github": "",

    "education": [
        {{
            "degree": "",
            "institution": "",
            "year": "",
            "cgpa": ""
        }}
    ],

    "skills": [],

    "projects": [
        {{
            "title": "",
            "description": "",
            "technologies": []
        }}
    ],

    "experience": [
        {{
            "company": "",
            "role": "",
            "duration": ""
        }}
    ],

    "certifications": [],

    "strengths": [],

    "career_domain": "",

    "experience_level": "",

    "summary": ""
}}

Resume:

{resume_text}
"""

        response = self.ai.generate(prompt)

        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        try:
            return json.loads(response)

        except Exception:
            return {
                "success": False,
                "raw_response": response
            }