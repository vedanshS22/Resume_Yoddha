def _normalize_skill(skill):
    if skill is None:
        return None
    return str(skill).strip().lower()


def find_matching_skills(
    resume_skills,
    jd_skills
):
    resume_map = {
        _normalize_skill(skill): skill
        for skill in resume_skills
        if _normalize_skill(skill)
    }

    matched = []
    for skill in jd_skills or []:
        norm = _normalize_skill(skill)
        if norm and norm in resume_map:
            matched.append(resume_map[norm])

    return matched


def find_missing_skills(
    resume_skills,
    jd_skills
):
    resume_set = {
        _normalize_skill(skill)
        for skill in resume_skills
        if _normalize_skill(skill)
    }

    missing = []
    for skill in jd_skills or []:
        norm = _normalize_skill(skill)
        if norm and norm not in resume_set:
            missing.append(skill)

    return missing