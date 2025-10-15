import sys
import os
import PyPDF2
import spacy
import re
sys.path.append(os.path.dirname(__file__))
from constants import SKILLS_DB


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

    # spaCy's doc object is more effecient for this
    doc = nlp(resume_text.lower())

    for token in doc:
        if token.text in SKILLS_DB:
            found_skills.add(token.text)

    return list(found_skills)

if __name__ == '__main__':
    resume_path = "backend/sample_resume.pdf"

    extracted_text = extract_text_from_pdf(resume_path)
    if extracted_text:
        name = extract_name(extracted_text)
        email, phone = extract_contact_info(extracted_text)
        skills = extract_skills(extracted_text)

        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Skills: {skills}")

