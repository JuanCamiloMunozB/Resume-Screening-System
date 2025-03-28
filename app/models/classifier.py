from pyformlang.finite_automaton import DeterministicFiniteAutomaton, State, Symbol

def classify_resume(resume_data: dict, job_requirements: dict) -> dict:
    classification = check_requirements(resume_data, job_requirements)
    resume_data["classification"] = classification
    return resume_data 

def build_dfa(job_requirements: dict) -> DeterministicFiniteAutomaton:
   dfa = DeterministicFiniteAutomaton()
   start = State("start")
   in_progress = State("in_progress")
   hQualified = State("Highly Qualified")
   nReview = State("Needs Review")
   rejected = State("Rejected")

   dfa.add_start_state(start)
   dfa.add_final_state(hQualified)
   dfa.add_final_state(nReview)
   dfa.add_final_state(rejected)

   education = Symbol("education")
   experience = Symbol("experience")
   skills = Symbol("skills")

   if job_requirements.get("education"):
        dfa.add_transition(start, education, in_progress)
   if job_requirements.get("experience"):
        dfa.add_transition(start, experience, in_progress)
   if job_requirements.get("skills"):
        dfa.add_transition(start, skills, in_progress)

   if job_requirements.get("education"):
        dfa.add_transition(in_progress, education, in_progress)
   if job_requirements.get("experience"):
        dfa.add_transition(in_progress, experience, in_progress)
   if job_requirements.get("skills"):
        dfa.add_transition(in_progress, skills, in_progress)

   if job_requirements.get("education") and job_requirements.get("experience") and job_requirements.get("skills"):
      dfa.add_transition(in_progress, Symbol("all_met"), hQualified)
   
   dfa.add_transition(in_progress, Symbol("needs_review"), nReview)

   dfa.add_transition(start, Symbol("rejected"), rejected)

   return dfa

def check_requirements(resume_data: dict, job_requirements: dict) -> bool:
    
    symbols = []
   
    if set(resume_data.get("education", [])) & set(job_requirements.get("education", [])):
        symbols.append(Symbol("education"))
    if set(resume_data.get("experience", [])) & set(job_requirements.get("experience", [])):
        symbols.append(Symbol("experience"))
    if set(resume_data.get("skills", [])) & set(job_requirements.get("skills", [])):
        symbols.append(Symbol("skills"))

    if not symbols:
        return "Rejected"
    elif all(sym in symbols for sym in [Symbol("education"), Symbol("experience"), Symbol("skills")]):
        return "Highly Qualified"
    else:
        return "Needs Review"



if __name__ == "__main__":
    job_requirements = {
        "education": ["B.Sc. in Computer Science"],
        "experience": ["Software Engineer"],
        "skills": ["Python", "Machine Learning"]
    }

    resumes = [
        {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "phone": "+1-234-567-8901",
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["Python", "Machine Learning"]
        },
        {
            "name": "Jane Smith",
            "email": "jane.smith@example.com",
            "phone": "+1-234-567-8902",
            "education": ["B.Sc. in Mathematics"],
            "experience": [],
            "skills": ["Python"]
        },
        {
            "name": "Alice Johnson",
            "email": "Alice.doe@example.com",
            "phone": "+1-234-567-8903",
            "education": [],
            "experience": [],
            "skills": []
        }
    ]

    for resume in resumes:
        result = classify_resume(resume, job_requirements)
        print(f"Nombre: {result['name']}, Clasificación: {result['classification']}")
 