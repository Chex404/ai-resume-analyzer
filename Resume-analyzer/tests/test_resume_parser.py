import pytest

from app.scoring.domain_classifier import infer_domain
from app.scoring.jd_matcher import match_resume_to_jd
from app.scoring.scorer import calculate_scores
from app.services.constants import CASE_SENSITIVE_SKILLS, DOMAIN_SKILLS, SKILLS_DB
from app.services.resume_service import extract_contact_info, extract_name, extract_skills


@pytest.mark.parametrize("skill", SKILLS_DB)
def test_every_skill_can_be_found(skill):
    written = CASE_SENSITIVE_SKILLS.get(skill, [skill])[0]
    assert skill in extract_skills(f"Worked with {written}, among others.")
    assert skill in extract_skills(f"Worked with {written}.")


@pytest.mark.parametrize("text, wrong", [
    ("JavaScript", "java"),
    ("MySQL and NoSQL", "sql"),
    ("Interested in capital markets", "rest"),
    ("Interested in capital markets", "api"),
    ("digital products", "git"),
    ("scalable systems", "scala"),
    ("detects corn rust", "rust"),
    ("R&D team", "r"),
    ("ready to go live", "go"),
    ("ASP.NET", ".net"),
    ("see github.com/someone", "github"),
])
def test_lookalikes_are_not_skills(text, wrong):
    assert wrong not in extract_skills(text)


@pytest.mark.parametrize("text, skill", [
    ("NodeJS", "node.js"),
    ("sklearn", "scikit-learn"),
    ("Object-Oriented Programming", "object oriented programming"),
    ("machine\nlearning", "machine learning"),
    ("REST APIs", "rest api"),
    ("C/C++", "c++"),
])
def test_common_spellings(text, skill):
    assert skill in extract_skills(text)


@pytest.mark.parametrize("text, digits", [
    ("+91 98765 43210", "919876543210"),
    ("+91 98-765-43210", "919876543210"),
    ("(987) 654-3210", "9876543210"),
    ("987.654.3210", "9876543210"),
    ("9876543210", "9876543210"),
])
def test_phone_formats(text, digits):
    email, phone = extract_contact_info(f"Contact: test123@ex.com | {text} | Pune")
    assert email == "test123@ex.com"
    assert "".join(c for c in phone if c.isdigit()) == digits


def test_years_are_not_a_phone_number():
    assert extract_contact_info("2019 - 2020, 2021 - 2022, 2024 – 2028")[1] is None


def test_name_is_read_from_first_line():
    assert extract_name("ASHA RAO KUMAR\n+91 98765 43210 | linkedin.com/in/asha") == "ASHA RAO KUMAR"


def test_every_domain_skill_is_in_the_database():
    for domain, skills in DOMAIN_SKILLS.items():
        assert skills <= set(SKILLS_DB), domain


def test_domain_inference():
    assert infer_domain(["nursing", "patient care"]) == "healthcare"
    assert infer_domain([]) == "general"


def test_jd_match():
    result = match_resume_to_jd("Python, C++, Docker", "We need C++, Python, Node.js and Kubernetes")
    assert result == {
        "match_score": 50,
        "matched_skills": ["c++", "python"],
        "missing_skills": ["kubernetes", "node.js"],
    }


def test_scores_stay_between_0_and_100():
    raw = "Skills\n• Go. Run. Do it.\n"
    scores = calculate_scores(raw.lower(), raw)
    assert all(0 <= scores[k]["score"] <= 100 for k in ("keyword", "impact", "readability"))
