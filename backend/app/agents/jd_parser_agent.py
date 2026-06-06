import json

from app.services.groq_service import llm


def parse_job_description(jd_text):

    try:

        prompt = f"""
You are an ATS Job Description Parser.

Extract information and return ONLY valid JSON.

Return format:

{{
    "job_title":"",
    "required_skills":[],
    "preferred_skills":[],
    "experience_required":"",
    "education_required":"",
    "responsibilities":[],
    "qualifications":[],
    "preferred_qualifications":[],
    "preferred_experience":[],
    "required skills":[],

}}

Job Description:

{jd_text}
"""

        response = llm.invoke(prompt)

        result = response.content.strip()

        result = result.replace("```json", "")
        result = result.replace("```", "")
        result = result.strip()

        return json.loads(result)

    except Exception as e:

        return {
            "error": str(e)
        }