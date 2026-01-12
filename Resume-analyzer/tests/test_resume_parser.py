import pytest
from ..backend.app.services.resume_service import extract_skills, extract_contact_info

def test_extract_skills_multiphase():
    sample_text = "I am skilled in python programming and project management."
    skills = extract_skills(sample_text)
    assert "python programming" in skills or "python management" in skills

def test_extract_contact_info_varied_formats():
    sample_text = "Contact me at test123@ex.com or +91 99-401-25962."
    email, phone = extract_contact_info(sample_text)
    assert email == "test123@ex.com"
    assert phone.endswith("25962")
