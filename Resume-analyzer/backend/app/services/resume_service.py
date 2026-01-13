import sys
import os
import spacy
import re
import json
sys.path.append(os.path.dirname(__file__))
from app.parser.pdf_extractor import extract_text_from_pdf
from app.scoring.scorer import calculate_scores
from app.preprocessing.text_cleaner import clean_text
from app.preprocessing.skill_extractor import extract_skills
from app.scoring.jd_matcher import match_resume_to_jd
from constants import SKILLS_DB

nlp = spacy.load('en_core_web_sm')


def extract_name(resume_text: str) -> str:
    """
    Extracts the name fro  the resume text using spaCy's NER.
    """
    #Process the text with the spaCy model
    doc = nlp(resume_text)

    #Look for entities labeled as 'PERSON'
    for ent in doc.ents:
        if ent.label_ == 'PERSON':
            return ent.text
    return None


def extract_contact_info(resume_text: str):
    """
    Extracts email and phone number from the resume text using regex.
    """

    email = re.search(r'[\w\.-]+@[\w\.-]+', resume_text)

    # Simple regex for a standard phone number format
    phone = re.search(r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b', resume_text)

    email_text = email.group(0) if email else None
    phone_text = phone.group(0) if phone else None

    return email_text, phone_text


def analyze_resume(pdf_path: str, job_description: str |  None = None):
    """
    Main function to analyze a resume PDF from its path.
    """

    raw_text = extract_text_from_pdf(pdf_path)
    text = clean_text(raw_text)
    if not text:
        return None
    
    jd_match = None
    jd_skills = None

    if job_description and job_description.strip():
        jd_match = match_resume_to_jd(raw_text, job_description)
        jd_skills = jd_match["matched_skills"] + jd_match["missing_skills"]

   
    # if job_description and job_description.strip():
    #     clean_jd = clean_text(job_description)
    #     jd_skills = extract_skills(clean_jd) if clean_jd else None

    name = extract_name(raw_text)
    email, phone = extract_contact_info(raw_text)
    skills = extract_skills(text)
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

