import json


def _normalize_skill(skill):
    if skill is None:
        return None
    if isinstance(skill, str):
        normalized = skill.strip().lower()
        return normalized if normalized else None
    return str(skill).strip().lower()


def _extract_skills(value):
    if value is None:
        return []
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
            if isinstance(parsed, list):
                return parsed
        except Exception:
            pass
        return [value]
    if isinstance(value, dict):
        return []
    return list(value)


def _collect_resume_skills(resume_data):
    skills = resume_data.get("skills", [])
    normalized = [
        _normalize_skill(skill)
        for skill in _extract_skills(skills)
        if _normalize_skill(skill)
    ]
    return list(dict.fromkeys(normalized))


def _collect_jd_skills(jd_data):
    skills = []
    for key in ["required_skills", "required skills", "preferred_skills", "preferred skills"]:
        skills.extend(_extract_skills(jd_data.get(key, [])))

    normalized = [
        _normalize_skill(skill)
        for skill in skills
        if _normalize_skill(skill)
    ]
    return list(dict.fromkeys(normalized))


def calculate_ats_score(
    resume_data,
    jd_data
):
    resume_skills = _collect_resume_skills(resume_data)
    jd_skills = _collect_jd_skills(jd_data)

    matched_skills = [
        skill for skill in resume_skills
        if skill in jd_skills
    ]

    missing_skills = [
        skill for skill in jd_skills
        if skill not in resume_skills
    ]

    if len(jd_skills) == 0:
        return {
            "ats_score": 0.0,
            "matched_skills": [],
            "missing_skills": []
        }

    score = round(
        (len(matched_skills) / len(jd_skills)) * 100,
        2
    )

    return {
        "ats_score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }