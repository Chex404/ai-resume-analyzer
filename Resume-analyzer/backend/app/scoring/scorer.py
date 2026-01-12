import spacy
import textstat

from app.services.constants import SKILLS_DB, ACTION_VERBS
from app.preprocessing.skill_extractor import extract_skills

nlp = spacy.load('en_core_web_sm')

def calculate_scores(clean_text: str, raw_text: str):
    """
    Calculates vaarious scores for the resume.
    """
    # 1. Keyword Score (based on how many skills from our DB are found)
    found_skills = extract_skills(clean_text)

    # Score is a percentage of skills found from our database
    keyword_score = (len(found_skills) / len(SKILLS_DB)) * 100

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
        "keyword": {
            "score": round(keyword_score),
            "found_skills": found_skills
        },
        "readability": {
            "score": round(readability_score),
            "grade_level": readability_grade
        },
        "impact": {
            "score": round(impact_score),
            "action_verbs": action_verb_count
        }
    }

