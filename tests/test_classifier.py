import pytest
from pyformlang.finite_automaton import State, Symbol
from app.models.classifier import classify_resume


@pytest.fixture
def job_requirements():
    return {
        "skills": ["Python", "Machine Learning", "Flask"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }


def test_highly_qualified(job_requirements):
    resume = {
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "+1-111-111-1111",
        "education": ["B.Sc. in Computer Science, XYZ University"],
        "experience": ["Software Engineer at ABC Corp"],
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Highly Qualified"


def test_needs_review_partial_match(job_requirements):
    resume = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "phone": "+1-222-222-2222",
        "education": ["B.Sc. in Computer Science"],
        "experience": ["Intern at Tech Company"],  
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_rejected_no_match(job_requirements):
    resume = {
        "name": "Mark Smith",
        "email": "mark@example.com",
        "phone": "+1-333-333-3333",
        "education": ["High School"],
        "experience": ["Salesperson"],
        "skills": ["Communication", "Teamwork"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Rejected"


def test_empty_resume(job_requirements):
    resume = {
        "name": "Empty User",
        "email": "empty@example.com",
        "phone": "+1-000-000-0000",
        "education": [],
        "experience": [],
        "skills": []
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Rejected"


def test_only_education(job_requirements):
    resume = {
        "name": "Edu User",
        "email": "edu@example.com",
        "phone": "+1-444-444-4444",
        "education": ["B.Sc. in Computer Science"],
        "experience": [],
        "skills": []
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"



def test_diff_education_but_valid_skills_experience(job_requirements):
    resume = {
        "name": "Diff Edu",
        "email": "edu@example.com",
        "phone": "+1-555-555-5555",
        "education": ["Bachelor of Arts in Literature"],
        "experience": ["Software Engineer at XYZ Inc"],
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_only_skills_present(job_requirements):
    resume = {
        "name": "Skill Only",
        "email": "skill@example.com",
        "phone": "+1-555-555-0000",
        "education": [],
        "experience": [],
        "skills": ["Python", "Flask", "Machine Learning"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_partial_skills_with_good_experience_education(job_requirements):
    resume = {
        "name": "Partial Skill",
        "email": "partial@example.com",
        "phone": "+1-555-111-2222",
        "education": ["B.Sc. in Computer Science"],
        "experience": ["Software Engineer"],
        "skills": ["Python", "Excel"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_no_skills_with_valid_experience_and_education(job_requirements):
    resume = {
        "name": "No Skills",
        "email": "noskills@example.com",
        "phone": "+1-666-777-8888",
        "education": ["B.Sc. in Computer Science"],
        "experience": ["Software Engineer"],
        "skills": []
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_no_experience_with_valid_education_and_skills(job_requirements):
    resume = {
        "name": "No Exp",
        "email": "noexp@example.com",
        "phone": "+1-999-111-1111",
        "education": ["B.Sc. in Computer Science"],
        "experience": [],
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_only_experience_present(job_requirements):
    resume = {
        "name": "Only Exp",
        "email": "onlyexp@example.com",
        "phone": "+1-000-999-8888",
        "education": [],
        "experience": ["Software Engineer"],
        "skills": []
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_skills_with_case_variations(job_requirements):
    resume = {
        "name": "Case Sensitive",
        "email": "cases@example.com",
        "phone": "+1-111-111-0000",
        "education": ["B.Sc. in Computer Science"],
        "experience": ["Software Engineer"],
        "skills": ["python", "MACHINE LEARNING", "flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Highly Qualified"


def test_skills_with_typo(job_requirements):
    resume = {
        "name": "Typo",
        "email": "typo@example.com",
        "phone": "+1-121-212-1212",
        "education": ["B.Sc. in Computer Science"],
        "experience": ["Software Engineer"],
        "skills": ["Pyhton", "Machine Learning", "Flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_similar_education_string(job_requirements):
    resume = {
        "name": "Similar Edu",
        "email": "similar@example.com",
        "phone": "+1-313-131-3131",
        "education": ["Bachelor in Computing"],
        "experience": ["Software Engineer"],
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Needs Review"


def test_resume_with_irrelevant_data(job_requirements):
    resume = {
        "name": "Irrelevant",
        "email": "irrelevant@example.com",
        "phone": "+1-919-292-3333",
        "education": ["Dance Certification"],
        "experience": ["Actor at Theater Group"],
        "skills": ["Singing", "Public Speaking"]
    }
    result = classify_resume(resume, job_requirements)
    assert result["classification"] == "Rejected"

