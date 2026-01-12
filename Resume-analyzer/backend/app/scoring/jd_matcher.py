from app.preprocessing.text_cleaner import clean_text
from app.preprocessing.skill_extractor import extract_skills

def match_resume_to_jd(resume_text: str, jd_text: str):
    """
    Compare resume against job description and return match insights.
    """
    clean_resume = clean_text(resume_text)
    clean_jd = clean_text(jd_text)

    resume_skills = set(extract_skills(clean_resume))
    jd_skills = set(extract_skills(clean_jd))

    matched_skills = list(resume_skills & jd_skills)
    missing_skills = list(jd_skills - resume_skills)

    match_score = 0
    if jd_skills:
        match_score = round((len(matched_skills) / len(jd_skills)) * 100)

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }