from app.services.groq_service import llm


def review_resume(
    parsed_resume,
    parsed_jd
):

    prompt = f"""
You are a world-class Senior Technical Recruiter, ATS Expert,
Resume Writer, Career Coach, and Hiring Manager.

Your task is to review the candidate's resume against the Job Description
and provide highly actionable feedback.

====================
JOB DESCRIPTION
====================

{parsed_jd}

====================
RESUME
====================

{parsed_resume}

====================
ANALYSIS RULES
====================

Perform a detailed ATS and recruiter-style review.

Analyze:

1. Skills Match
   - Skills present in JD and Resume
   - Missing skills
   - Important technologies missing

2. Keywords Match
   - Missing ATS keywords
   - Missing tools
   - Missing frameworks

3. Experience Review
   - Weak experience statements
   - Generic bullet points
   - Missing measurable achievements

4. Project Review
   - Weak project descriptions
   - Missing technical details
   - Missing impact metrics

5. ATS Optimization
   - Missing keywords
   - Missing sections
   - Formatting suggestions

6. Quantification Suggestions
   - Where metrics can be added
   - Examples of stronger bullets

7. Action Verb Improvements
   Replace weak words such as:
   - Worked
   - Helped
   - Responsible for

   With stronger words:
   - Developed
   - Engineered
   - Designed
   - Optimized
   - Automated
   - Implemented

8. Recruiter Feedback
   - Strengths
   - Weaknesses
   - Hiring concerns

9. ATS Score Estimate
   Give an estimated ATS score out of 100.

====================
IMPORTANT RULES
====================

- Be specific.
- Do not give generic advice.
- Use the resume content.
- Use the job description content.
- Suggest exact improvements.
- Suggest exact missing keywords.
- Rewrite weak bullet points professionally.
- Return ONLY valid JSON.
- No markdown.
- No explanation outside JSON.

====================
OUTPUT FORMAT
====================

{{
    "ats_score_estimate": 0,

    "strengths": [],

    "weaknesses": [],

    "matched_skills": [],

    "missing_skills": [],

    "missing_keywords": [],

    "weak_points": [
        {{
            "original": "",
            "improved": ""
        }}
    ],

    "project_improvements": [
        {{
            "original": "",
            "improved": ""
        }}
    ],

    "experience_improvements": [
        {{
            "original": "",
            "improved": ""
        }}
    ],

    "quantification_suggestions": [],

    "ats_recommendations": [],

    "recruiter_feedback": []
}}
"""

    response = llm.invoke(
        prompt
    )

    content = response.content

    content = content.replace(
        "```json",
        ""
    )

    content = content.replace(
        "```",
        ""
    )

    return content.strip()