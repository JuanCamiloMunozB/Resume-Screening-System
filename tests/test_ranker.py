import pytest
from app.models.ranker import rank_resumes

def test_rank_resumes_valid_input():
    job_requirements = {
        "skills": ["Python", "Machine Learning"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

    resumes = [
        {
            "name": "John Doe",
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["MACHINE LEARNING", "python"]
        },
        {
            "name": "Jane Smith",
            "education": ["B.Sc. in Mathematics"],
            "experience": [],
            "skills": ["Python"]
        },
        {
            "name": "Alice Johnson",
            "education": [],
            "experience": [],
            "skills": []
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["name"] == "John Doe"
    assert ranked_resumes[1]["name"] == "Jane Smith"
    assert ranked_resumes[2]["name"] == "Alice Johnson"

def test_rank_resumes_empty_resumes():
    job_requirements = {
        "skills": ["Python", "Machine Learning"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

    resumes = []
    with pytest.raises(ValueError, match="La lista de resumes no puede estar vacía"):
        rank_resumes(resumes, job_requirements)

def test_rank_resumes_empty_job_requirements():
    job_requirements = {}
    resumes = [
        {
            "name": "John Doe",
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["MACHINE LEARNING", "python"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] == 0  # Puntaje debe ser 0 si no hay requisitos
    assert ranked_resumes[0]["name"] == "John Doe"

def test_rank_resumes_both_empty():
    job_requirements = {}
    resumes = []
    with pytest.raises(ValueError, match="La lista de resumes y los requisitos del trabajo no pueden estar vacíos"):
        rank_resumes(resumes, job_requirements)

def test_rank_resumes_case_insensitivity():
    job_requirements = {
        "skills": ["Python"],
        "experience": [],
        "education": []
    }

    resumes = [
        {
            "name": "John Doe",
            "education": [],
            "experience": [],
            "skills": ["PYTHON"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] > 0

def test_rank_resumes_no_matching_skills():
    job_requirements = {
        "skills": ["Java"],
        "experience": [],
        "education": []
    }

    resumes = [
        {
            "name": "John Doe",
            "education": [],
            "experience": [],
            "skills": ["Python"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] == 0

def test_rank_resumes_partial_match():
    job_requirements = {
        "skills": ["Python", "Java"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

    resumes = [
        {
            "name": "Jane Smith",
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["Python"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] > 0

def test_rank_resumes_no_requirements():
    job_requirements = {}

    resumes = [
        {
            "name": "John Doe",
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["Python"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] == 0  # Puntaje debe ser 0 si no hay requisitos
    assert ranked_resumes[0]["name"] == "John Doe"

def test_rank_resumes_empty_resume_fields():
    job_requirements = {
        "skills": ["Python"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

    resumes = [
        {
            "name": "Empty Fields",
            "education": [],
            "experience": [],
            "skills": []
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] == 0

def test_rank_resumes_duplicate_skills():
    job_requirements = {
        "skills": ["Python"],
        "experience": [],
        "education": []
    }

    resumes = [
        {
            "name": "John Doe",
            "education": [],
            "experience": [],
            "skills": ["Python", "Python"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] == 10  # Ahora evita contar duplicados

def test_rank_resumes_multiple_resumes_same_score():
    job_requirements = {
        "skills": ["Python"],
        "experience": [],
        "education": []
    }

    resumes = [
        {
            "name": "John Doe",
            "education": [],
            "experience": [],
            "skills": ["Python"]
        },
        {
            "name": "Jane Smith",
            "education": [],
            "experience": [],
            "skills": ["Python"]
        }
    ]

    ranked_resumes = rank_resumes(resumes, job_requirements)
    assert ranked_resumes[0]["score"] == ranked_resumes[1]["score"]
    assert ranked_resumes[0]["name"] in ["John Doe", "Jane Smith"]
    assert ranked_resumes[1]["name"] in ["John Doe", "Jane Smith"]
