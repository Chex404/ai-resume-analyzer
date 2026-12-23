from app.services.constants import DOMAIN_SKILLS

def infer_domain(found_skills: list[str]) -> str:
    domain_scores = {}

    found_skills = set(skill.lower() for skill in found_skills)

    for domain, skills in DOMAIN_SKILLS.items():
        domain_scores[domain] = len(found_skills & skills)

    best = max(domain_scores, key=domain_scores.get)

    # fallback if nothing matches
    return best if domain_scores[best] > 0 else "general"

