import PyPDF2
import spacy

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

if __name__ == '__main__':
    resume_path = 'backend/sample_resume.pdf'

    extracted_text = extract_text_from_pdf(resume_path)
    if extracted_text:
        print(f"Extracted Text:{extracted_text}")