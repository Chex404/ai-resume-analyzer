import spacy
import re
import json
from app.parser.pdf_extractor import extract_text_from_pdf
from app.scoring.scorer import calculate_scores
from app.preprocessing.text_cleaner import clean_text
from app.preprocessing.skill_extractor import extract_skills
from app.scoring.jd_matcher import match_resume_to_jd

nlp = spacy.load('en_core_web_sm')


NAME_LINE = re.compile(r"^[^\W\d_][\w.'-]*(?: [^\W\d_][\w.'-]*){1,3}$")
NOT_A_NAME = {"resume", "curriculum", "vitae", "cv", "profile", "summary", "education", "experience"}


def extract_name(resume_text: str) -> str | None:
    """
    Extracts the name from the resume text.
    A resume nearly always opens with the name, so try the first line,
    then fall back to spaCy's NER.
    """
    first_line = next((" ".join(l.split()) for l in resume_text.splitlines() if l.strip()), "")
    if NAME_LINE.match(first_line) and not NOT_A_NAME & set(first_line.lower().split()):
        return first_line

    #Process the text with the spaCy model
    doc = nlp(resume_text)

    #Look for entities labeled as 'PERSON'
    for ent in doc.ents:
        if ent.label_ == 'PERSON':
            return ent.text.splitlines()[0].strip()
    return None


def extract_contact_info(resume_text: str):
    """
    Extracts email and phone number from the resume text using regex.
    """

    email = re.search(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', resume_text)

    # A 10-digit number however it is grouped (98765 43210, 987-654-3210,
    # (987) 654-3210), with an optional country code
    phone = re.search(r'(?<![\d+])(?:\+?\d{1,3}[-. ]?)?\(?\d(?:[-. ()]{0,2}\d){9}(?!\w)', resume_text)

    email_text = email.group(0) if email else None
    phone_text = phone.group(0) if phone else None

    return email_text, phone_text


def analyze_resume(pdf_path: str, job_description: str |  None = None):
    """
    Main function to analyze a resume PDF from its path.
    """

    raw_text = extract_text_from_pdf(pdf_path)
    if not raw_text:
        return None

    text = clean_text(raw_text)
    if not text:
        return None
    
    jd_match = None
    jd_skills = None

    if job_description and job_description.strip():
        jd_match = match_resume_to_jd(raw_text, job_description)
        jd_skills = jd_match["matched_skills"] + jd_match["missing_skills"]

    name = extract_name(raw_text)
    email, phone = extract_contact_info(raw_text)
    skills = extract_skills(raw_text)
    scores = calculate_scores(clean_text=text, raw_text=raw_text, jd_skills=jd_skills)

    return {
        "name": name,
        "email": email, 
        "phone": phone,
        "skills": skills,
        "scores": scores,
        "jd_match": jd_match
    }


if __name__ == '__main__':
    resume_path = "backend/sample_resume.pdf"

    analysis_result = analyze_resume(resume_path)
    if analysis_result:
        print(json.dumps(analysis_result, indent = 4))

