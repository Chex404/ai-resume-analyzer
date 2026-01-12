import re

def clean_text(text: str) -> str:
    """
    Normalize resume text before analysis.
    """
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    return text.strip()
