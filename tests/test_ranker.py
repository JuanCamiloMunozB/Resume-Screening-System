import pytest
from app.models.ranker import rank_resumes, score_resume, build_fst
from pyformlang.fst import FST


def test_rank_resumes_valid_input():

    job_reqs = {
        "skills": ["Python", "ML"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. CS"]
    }
    
    resumes = [
        {"name": "Full Match", "skills": ["Python", "ML"], "experience": ["Software Engineer"], "education": ["B.Sc. CS"]},
        {"name": "Partial Match", "skills": ["Python"], "experience": [], "education": ["B.Sc. CS"]},
        {"name": "No Match", "skills": [], "experience": [], "education": []}
    ]
    
    ranked = rank_resumes(resumes, job_reqs)
    assert [r["name"] for r in ranked] == ["Full Match", "Partial Match", "No Match"]

def test_rank_resumes_empty_input():
    """Test con lista vacía de resumes - versión adaptada al código actual"""
    job_reqs = {
        "skills": ["Python", "Machine Learning"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

  
    result = rank_resumes([], job_reqs)
    assert isinstance(result, list)
    assert len(result) == 0
def test_rank_resumes_case_insensitive_matching():
   
    resumes = [{"name": "Dev", "skills": ["PYTHON"], "experience": [], "education": []}]
    ranked = rank_resumes(resumes, {"skills": ["Python"]})
    assert ranked[0]["score"] > 0

def test_rank_resumes_weights_calculation():
 
    job_reqs = {
        "skills": ["Python", "ML"],  
        "education": ["PhD"]         
    }
    
    resume = {"name": "Candidate", "skills": ["Python"], "education": ["PhD"]}
    ranked = rank_resumes([resume], job_reqs)
    assert ranked[0]["score"] == 30  

def test_rank_resumes_ties_handling():
  
    resumes = [
        {"name": "A", "skills": ["Python"]},
        {"name": "B", "skills": ["Python"]}
    ]
    ranked = rank_resumes(resumes, {"skills": ["Python"]})
    assert {r["name"] for r in ranked} == {"A", "B"}


def test_score_resume_full_match():
    """Test score con match completo"""
    resume = {"skills": ["Python"], "education": ["B.Sc. CS"]}
    job_reqs = {"skills": ["Python"], "education": ["B.Sc. CS"]}
    assert score_resume(resume, job_reqs) == 30  

def test_score_resume_no_match():
    """Test score sin matches"""
    resume = {"skills": ["Java"]}
    job_reqs = {"skills": ["Python"]}
    assert score_resume(resume, job_reqs) == 0

def test_score_resume_partial_match():
    """Test score con match parcial"""
    resume = {"skills": ["Python"], "education": []}
    job_reqs = {"skills": ["Python", "ML"], "education": ["PhD"]}
    assert score_resume(resume, job_reqs) == 10  # Solo Python

def test_score_resume_empty_requirements():
    """Test con requisitos vacíos"""
    assert score_resume({"skills": ["Python"]}, {}) == 0

def test_score_resume_substring_matching():
    
    resume = {"skills": ["Python Programming"]}
    job_reqs = {"skills": ["Python"]}
    assert score_resume(resume, job_reqs) > 0


def test_build_fst_structure():
    fst = build_fst({"skills": ["Python"]})
    assert isinstance(fst, FST)
    assert len(fst.start_states) == 1
    assert len(fst.final_states) == 1

def test_build_fst_transitions():
    fst = build_fst({"skills": ["Python"]})
    
    has_python_transition = any(
        sym.value == "Python" and "10" in outputs 
        for (s_from, sym), dests in fst.transitions.items()
        for (s_to, outputs) in dests
    )
    assert has_python_transition

def test_build_fst_empty_input():
    fst = build_fst({})
    assert len(fst.start_states) == 1
    assert len(fst.final_states) == 1

def test_build_fst_multiple_skills():
   fst = build_fst({"skills": ["Python", "Java"]})
    python_count = sum(
        1 for (s_from, sym), dests in fst.transitions.items()
        if sym.value == "Python"
    )
    assert python_count == 1

def test_build_fst_epsilon_transitions():
    fst = build_fst({"skills": ["Python"]})
    epsilon_count = sum(
        1 for (s_from, sym), dests in fst.transitions.items()
        if sym.value == "epsilon"
    )
    assert epsilon_count > 0