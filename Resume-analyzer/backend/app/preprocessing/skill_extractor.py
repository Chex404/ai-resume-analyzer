from app.services.constants import SKILLS_DB

def extract_skills(resume_text: str):
    """
    Extract skills from the resume text based on a predefined list.
    """

    found_skills = set()
    cleaned_text = resume_text.lower()

    for skill in SKILLS_DB:
        if skill.lower() in cleaned_text:
            found_skills.add(skill)

    # # spaCy's doc object is more effecient for this
    # doc = nlp(resume_text.lower())

    # for token in doc:
    #     if token.text in SKILLS_DB:
    #         found_skills.add(token.text)

    return list(found_skills)