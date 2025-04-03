from pyformlang.fst import FST
from pyformlang.finite_automaton import State, Symbol
from typing import Optional

def rank_resumes(resumes: list, job_requirements: dict) -> list:
    fst = build_fst(job_requirements) if job_requirements else None

    for resume in resumes:
        resume["score"] = score_resume(resume, fst)

    return sorted(resumes, key=lambda x: x["score"], reverse=True)


def build_fst(job_requirements: dict) -> FST:
    fst = FST()

    start_state = State(0)
    fst.add_start_state(start_state)

    final_state = State(1)
    fst.add_final_state(final_state)

    weights = {
        "skills": 10,
        "education": 20,
        "experience": 15
    }

    for category in ["skills", "education", "experience"]:
        for item in job_requirements.get(category, []):
            fst.add_transition(
                start_state,
                Symbol(item.lower()),
                final_state,
                [weights[category]]
            )

    return fst


def score_resume(resume_data: dict, fst: Optional[FST]) -> int:
    if not fst:
        return 0

    score = 0
    seen_items = set()

    category_weights = {
        "skills": 10,
        "education": 20,
        "experience": 15
    }

    # Obtener los requisitos del FST
    requirements = set()
    for transition in fst.transitions:
        if len(transition) >= 2:  
            from_state, symbol = transition[:2]  
            requirements.add(symbol.value.lower())

    # Revisar cada categoría del currículum
    for category in ["skills", "education", "experience"]:
        for item in resume_data.get(category, []):
            item_lower = item.lower()
            if item_lower not in seen_items:
                seen_items.add(item_lower)

                
                for requirement in requirements:
                    if requirement in item_lower:  
                        score += category_weights.get(category, 0) 
                        break  

    return score

if __name__ == "__main__":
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
            "skills": [ "MACHINE LEARNING", "python"]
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
    for resume in ranked_resumes:
        print(f"Nombre: {resume['name']}, Puntaje: {resume['score']}")
