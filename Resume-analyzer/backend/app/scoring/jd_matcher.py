from app.preprocessing.skill_extractor import extract_skills


def match_resume_to_jd(resume_text: str, jd_text: str):
    """
    Compare resume against job description and return match insights.
    """
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(jd_text))

    matched_skills = sorted(resume_skills & jd_skills)
    missing_skills = sorted(jd_skills - resume_skills)

    match_score = 0
    if jd_skills:
        match_score = round((len(matched_skills) / len(jd_skills)) * 100)

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
