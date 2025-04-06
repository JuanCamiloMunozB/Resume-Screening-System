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
