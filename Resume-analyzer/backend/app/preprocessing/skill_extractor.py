from app.services.constants import SKILLS_DB
import re

def extract_skills(text: str, skill_set=None):
    """
    Extract skills from text using a provided skill set.
    Defaults to global SKILLS_DB.
    """

    if not text:
        return []

    skill_set = skill_set or SKILLS_DB
    text = text.lower()

    found_skills = set()

    for skill in skill_set:
        skill_lower = skill.lower()

        # word-boundary match for short skills like "r", "c"
        if len(skill_lower) <= 2:
            pattern = rf"\b{re.escape(skill_lower)}\b"
            if re.search(pattern, text):
                found_skills.add(skill)
        else:
            if skill_lower in text:
                found_skills.add(skill)

    return list(found_skills)
