from app.services.skill_match_service import (
    find_matching_skills,
    find_missing_skills
)


def generate_suggestions(
    ats_score,
    parsed_resume,
    parsed_jd
):

    suggestions = []

    matched_skills = find_matching_skills(
        parsed_resume.get("skills", []),
        parsed_jd.get("required_skills", [])
    )

    missing_skills = find_missing_skills(
        parsed_resume.get("skills", []),
        parsed_jd.get("required_skills", [])
    )

    if ats_score < 60:
        suggestions.append({
            "type": "ats_score",
            "message": "Resume ATS score is low. Focus on including more JD-aligned skills and experience."
        })
    elif ats_score < 80:
        suggestions.append({
            "type": "ats_score",
            "message": "Resume is partially optimized. Improve alignment with key JD skills and experience statements."
        })
    else:
        suggestions.append({
            "type": "ats_score",
            "message": "Resume is well optimized for the job description."
        })

    for skill in missing_skills:
        suggestions.append({
            "type": "missing_skill",
            "skill": skill,
            "message":
            f"Add '{skill}' to your resume. This skill is present in the Job Description but not semantically matched in your resume."
        })

    projects = parsed_resume.get(
        "projects",
        []
    )

    if len(projects) < 2:
        suggestions.append({
            "type": "projects",
            "message":
            "Add more projects to demonstrate practical experience."
        })

    experience = parsed_resume.get(
        "experience",
        []
    )

    if len(experience) == 0:
        suggestions.append({
            "type": "experience",
            "message":
            "Add internship or work experience if available."
        })

    certifications = parsed_resume.get(
        "certifications",
        []
    )

    if len(certifications) == 0:
        suggestions.append({
            "type": "certification",
            "message":
            "Adding certifications can improve ATS ranking."
        })

    if matched_skills and len(missing_skills) == 0:
        suggestions.append({
            "type": "skills",
            "message":
            "Your resume already semantically matches the job description skills well."
        })

    return suggestions
