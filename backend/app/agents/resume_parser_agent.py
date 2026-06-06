import json

from app.services.groq_service import llm


def parse_resume(resume_text):

    try:

        # ======================
        # Empty Resume Check
        # ======================

        if not resume_text:

            raise ValueError(
                "Resume text is empty"
            )

        if len(resume_text.strip()) < 20:

            raise ValueError(
                "Resume content too short"
            )

        # ======================
        # Prompt
        # ======================

        prompt = prompt = f"""
You are an ATS Resume Parser.

Extract information from the resume and return ONLY valid JSON.

Rules:
1. Return ONLY JSON.
2. No markdown.
3. No explanations.
4. If a field is not found, return empty string or empty list.
5. Extract all coding profiles if available.

Output format:

{{
    "name": "",
    "email": "",
    "phone": "",
    "location": "",

    "linkedin": "",
    "github": "",
    "portfolio": "",

    "coding_profiles": [
        {{
            "platform": "",
            "url": ""
        }}
    ],

    "skills": [],

    "education": [],

    "projects": [],

    "experience": [],

    "certifications": []
}}

Resume:

{resume_text}
"""

        # ======================
        # Call Groq
        # ======================

        response = llm.invoke(prompt)

        result = response.content.strip()

        # ======================
        # Remove markdown if any
        # ======================

        result = result.replace(
            "```json",
            ""
        )

        result = result.replace(
            "```",
            ""
        )

        result = result.strip()

        # ======================
        # Validate JSON
        # ======================

        parsed_data = json.loads(
            result
        )

        # ======================
        # Ensure keys exist
        # ======================

        parsed_data.setdefault(
            "name",
            ""
        )

        parsed_data.setdefault(
            "email",
            ""
        )

        parsed_data.setdefault(
            "phone",
            ""
        )

        parsed_data.setdefault(
            "skills",
            []
        )

        parsed_data.setdefault(
            "education",
            []
        )

        parsed_data.setdefault(
            "projects",
            []
        )

        parsed_data.setdefault(
            "experience",
            []
        )

        parsed_data.setdefault(
            "certifications",
            []
        )

        return parsed_data

    except json.JSONDecodeError:

        return {
            "error":
            "Invalid JSON returned by LLM"
        }

    except Exception as e:

        return {
            "error":
            str(e)
        }