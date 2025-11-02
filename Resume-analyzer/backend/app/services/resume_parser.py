import sys
import os
import PyPDF2
import spacy
import re
import textstat
import json
sys.path.append(os.path.dirname(__file__))
from constants import SKILLS_DB, ACTION_VERBS



nlp = spacy.load('en_core_web_sm')

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text from a given PDF file.

    Args:
        pdf_path(str): The file path to the PDF>

    Returns: 
        str: The extracted text from all the pages of the PDF.
    """

    text = ""
    try:
        with open(pdf_path, 'rb') as pdf_file:
            reader = PyPDF2.PdfReader(pdf_file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF file: {e}")
        return None
    return text

def extract_name(resume_text: str) -> str:
    """"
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

def calculate_scores(resume_text: str):
    """
    Calculates vaarious scores for the resume.
    """
    # 1. Keyword Score (based on how many skills from our DB are found)
    found_skills = extract_skills(resume_text)

    # Score is a percentage of skills found from our database
    keyword_score = (len(found_skills) / len(SKILLS_DB)) * 100

    # 2. Readability Score (using Flesch-Kincaid Grade Level)
    # Lower is better. A score of ~8-10 is considered good for a wide audience.
    # We'll normalize it to a 0-100 scale where higher is better.
    readability_grade = textstat.flesch_kincaid_grade(resume_text)
    # Let's say a grade of 15 is "0" and a grade of 5 is "100"
    readability_score = max(0, 100 - ((readability_grade - 5) * 10))

    # 3. Impact Score (based on action verbs)
    doc = nlp(resume_text.lower())
    action_verb_count = sum(1 for sent in doc.sents for token in sent if token.pos_ == "VERB" and token.lemma_ in ACTION_VERBS)
    # Normalize score based on a target of, say, 15 action verbs for a score of 100
    impact_score = min(100, (action_verb_count / 15) * 100)

    return {
        "keyword_score": round(keyword_score),
        "readability_score": round(readability_score),
        "impact_score": round(impact_score)
    }

def analyze_resume(pdf_path: str):
    """
    Main function to analyze a resume PDF from its path.
    """

    text = extract_text_from_pdf(pdf_path)
    if not text:
        return None
    
    name = extract_name(text)
    email, phone = extract_contact_info(text)
    skills = extract_skills(text)
    scores = calculate_scores(text)

    return {
        "name": name,
        "email": email, 
        "phone": phone,
        "skills": skills,
        "scores": scores
    }


if __name__ == '__main__':
    resume_path = "backend/sample_resume.pdf"

    analysis_result = analyze_resume(resume_path)
    if analysis_result:
        print(json.dumps(analysis_result, indent = 4))

