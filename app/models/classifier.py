from pyformlang.finite_automaton import DeterministicFiniteAutomaton, State, Symbol

from pyformlang.finite_automaton import DeterministicFiniteAutomaton, State, Symbol

from pyformlang.finite_automaton import (
    DeterministicFiniteAutomaton, State, Symbol,
    DuplicateTransitionError
)

def transition_exists(dfa: DeterministicFiniteAutomaton, state: State, symbol: Symbol) -> bool:
    return (state, symbol) in dfa._transition_function._transitions

def build_dfa(job_requirements: dict) -> DeterministicFiniteAutomaton:
    
    dfa = DeterministicFiniteAutomaton()
    
   
    s0 = State("s0")  
    s1 = State("s1") 
    s2 = State("s2") 
    s3 = State("s3") 
    trap = State("trap") 

   
    E = Symbol("E")
    X = Symbol("X")
    S = Symbol("S")
    
   
    dfa.add_start_state(s0)
    dfa.add_final_state(s3)
    
   
    dfa.add_transition(s0, E, s1)
    dfa.add_transition(s1, X, s2)
    dfa.add_transition(s2, S, s3)
    
  
    all_symbols = [E, X, S]
    for state in [s0, s1, s2, s3, trap]:
        for sym in all_symbols:
            if not transition_exists(dfa, state, sym):
                try:
                    dfa.add_transition(state, sym, trap)
                except DuplicateTransitionError:
                   
                    pass
    
   
    for sym in all_symbols:
        try:
            dfa.add_transition(trap, sym, trap)
        except DuplicateTransitionError:
            pass
    
    return dfa


def check_category(category: str, resume_data: dict, job_requirements: dict) -> bool:
   
    reqs = job_requirements.get(category, [])
    items = resume_data.get(category, [])
    
    
    if not reqs:
        return True
    if not items:
        return False
    
    if category == "skills":   
        return all(any(req.lower() == item.lower() for item in items) for req in reqs)
    else:
        
        return all(any(req in item for item in items) for req in reqs)

def check_requirements(resume_data: dict, job_requirements: dict) -> bool:
    
    edu_ok = check_category("education", resume_data, job_requirements)
    exp_ok = check_category("experience", resume_data, job_requirements)
    skills_ok = check_category("skills", resume_data, job_requirements)
    return edu_ok and exp_ok and skills_ok

def classify_resume(resume_data: dict, job_requirements: dict) -> dict:
   
    dfa = build_dfa(job_requirements)
    
   
    E_sym = Symbol("E")
    X_sym = Symbol("X")
    S_sym = Symbol("S")
    
   
    input_symbols = []
    if check_category("education", resume_data, job_requirements):
        input_symbols.append(E_sym)
    if check_category("experience", resume_data, job_requirements):
        input_symbols.append(X_sym)
    if check_category("skills", resume_data, job_requirements):
        input_symbols.append(S_sym)
    
 
    if dfa.accepts(input_symbols):
        classification = "Highly Qualified"
    else:
       
        if input_symbols:
            classification = "Needs Review"
        else:
            classification = "Rejected"
    
    resume_data["classification"] = classification
    return resume_data


if __name__ == "__main__":
   
    job_requirements = {
        "skills": ["Python", "Machine Learning", "Flask"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

    
    resume_data_hq = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1-234-567-8901",
        "education": ["B.Sc. in Computer Science, XYZ University"],
        "experience": ["Software Engineer at ABC Corp, 2019-2024"],
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    classified_resume_hq = classify_resume(resume_data_hq, job_requirements)
    print("Highly Qualified:", classified_resume_hq)

  
    
    resume_data_nr = {
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "phone": "+1-987-654-3210",
        "education": ["B.Sc. in Computer Science, ABC University"],
        "experience": ["Intern at XYZ Corp, 2021-2022"], 
        "skills": ["Python", "Machine Learning", "Flask"]
    }
    classified_resume_nr = classify_resume(resume_data_nr, job_requirements)
    print("Needs Review:", classified_resume_nr)

   
   
    resume_data_rj = {
        "name": "Mark Johnson",
        "email": "mark.j@example.com",
        "phone": "+1-555-555-5555",
        "education": ["High School Diploma"],
        "experience": ["Cashier at Local Store, 2018-2019"],
        "skills": ["Customer Service", "Sales"]
    }
    classified_resume_rj = classify_resume(resume_data_rj, job_requirements)
    print("Rejected:", classified_resume_rj)

