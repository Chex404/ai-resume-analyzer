import spacy
import textstat

from app.services.constants import SKILLS_DB, DOMAIN_SKILLS, ACTION_VERBS
from app.scoring.domain_classifier import infer_domain
from app.preprocessing.skill_extractor import extract_skills

nlp = spacy.load('en_core_web_sm')

def calculate_scores(clean_text: str, raw_text: str, jd_skills: list[str] | None = None):
    """
    Calculates vaarious scores for the resume.
    """
    # 1. Keyword Score (based on how many skills from our DB are found)
    found_skills = extract_skills(clean_text)

    # Score is a percentage of skills found from our database
    # JD-aware keyword scoring
    if jd_skills:
        matched = set(found_skills) & set(jd_skills)
        keyword_score = (len(matched) / max(len(jd_skills), 1)) * 100

        keyword_data = {
            "score": round(keyword_score),
            "mode": "jd",
            "matched_skills": list(matched),
            "missing_skills": list(set(jd_skills) - matched)
        }

    else:
        domain = infer_domain(found_skills)
        domain_skills = DOMAIN_SKILLS.get(domain, set())

        matched = set(found_skills) & domain_skills
        keyword_score = (len(matched) / max(len(domain_skills), 1)) * 100

        keyword_data = {
            "score": round(keyword_score),
            "mode": "domain",
            "domain": domain,
            "matched_skills": list(matched),
            "total_domain_skills": len(domain_skills)
        }

    # 2. Readability Score (using Flesch-Kincaid Grade Level)
    # Lower is better. A score of ~8-10 is considered good for a wide audience.
    # We'll normalize it to a 0-100 scale where higher is better.
    readability_grade = textstat.flesch_kincaid_grade(raw_text)
    # Let's say a grade of 15 is "0" and a grade of 5 is "100"
    readability_score = max(0, 100 - ((readability_grade - 5) * 10))

    # 3. Impact Score (based on action verbs)
    doc = nlp(clean_text.lower())
    action_verb_count = sum(1 for sent in doc.sents for token in sent if token.pos_ == "VERB" and token.lemma_ in ACTION_VERBS)
    # Normalize score based on a target of, say, 15 action verbs for a score of 100
    impact_score = min(100, (action_verb_count / 15) * 100)

    return {
        "keyword": keyword_data,
        "impact": {
            "score": impact_score,
            "action_verbs": action_verb_count
        },
        "readability": {
            "score": readability_score,
            "grade_level": round(readability_grade, 2)
        }
    }

