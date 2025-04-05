from pyformlang.fst import FST
from pyformlang.finite_automaton import State, Symbol
from typing import Optional

def rank_resumes(resumes: list, job_requirements: dict) -> list:
    for resume in resumes:
        resume["score"] = score_resume(resume, job_requirements)
    return sorted(resumes, key=lambda x: x["score"], reverse=True)

def build_fst(job_requirements: dict) -> FST:
    fst = FST()

    categories = ["skills", "education", "experience"]
    weights = {"skills": 10, "education": 20, "experience": 15}

    counts = [len(job_requirements.get(cat, [])) for cat in categories]
    total_states = 1 + sum(1 + c for c in counts)
    states = [State(i) for i in range(total_states)]
    fst.add_start_state(states[0])

    # Construye las transiciones “en serie” para cada categoría
    idx = 0
    for cat in categories:
        # transición marker: estados[idx] --[cat/epsilon]--> states[idx+1]
        fst.add_transition(
            states[idx],
            Symbol(cat),
            states[idx + 1],
            ["epsilon"]
        )
        idx += 1

        # por cada item, consume uno y emite peso
        for item in job_requirements.get(cat, []):
            fst.add_transition(
                states[idx],
                Symbol(item),
                states[idx + 1],
                [str(weights[cat])]
            )
            # Transición alternativa: falta --> input epsilon, output 0
            fst.add_transition(
                states[idx],
                Symbol("epsilon"),
                states[idx + 1],
                ["0"]
            )
            idx += 1

    fst.add_final_state(states[idx])

    return fst

def score_resume(resume_data: dict, job_requirements: dict) -> int:
    fst = build_fst(job_requirements)

    categories = ["skills", "education", "experience"]
    input_seq = []
    for cat in categories:
        input_seq.append(Symbol(cat))
        resume_items = resume_data.get(cat, [])

        for required_item in job_requirements.get(cat, []):
            matched = False
            for resume_item in resume_items:
                # Comparación semántica tolerante (subcadena + minúsculas)
                if required_item.lower() in resume_item.lower():
                    matched = True
                    break

            if matched:
                input_seq.append(Symbol(required_item))
            else:
                input_seq.append("epsilon")
    print(f"Input sequence: {input_seq}")
    translations = list(fst.translate(input_seq))
    print(f"Translations: {translations}")
    if not translations:
        return 0

    outputs = translations[0]
    score = sum(int(o) for o in outputs if o.isdigit())
    return score


if __name__ == "__main__":
    job_requirements = {
        "skills": ["Python", "Machine Learning"],
        "experience": ["Software Engineer"],
        "education": ["B.Sc. in Computer Science"]
    }

    fst = build_fst(job_requirements)

    print("=== Transiciones del FST ===")
    for (s_from, sym), dests in sorted(
        fst.transitions.items(),
        key=lambda kv: (str(kv[0][0]), str(kv[0][1]))
    ):
        for s_to, outputs in dests:
            outs = ", ".join(outputs)
            print(f"  {s_from} --[{sym} / {outs}]--> {s_to}")
    print()

    resumes = [
        {
            "name": "Alice",
            "skills": ["python", "Machine Learning"],
            "experience": ["Senior Software Engineer"],
            "education": ["B.Sc. in Computer Science"]
        },
        {
            "name": "Bob",
            "skills": ["Java", "Machine Learning"],
            "education": ["B.A. in History"],
            "experience": ["Data Analyst"]
        },
        {
            "name": "Charlie",
            "skills": ["Python", "Rust"],
            "education": ["M.Sc. in Computer Science"],
            "experience": ["Software Engineer"]
        }
    ]

    print("=== Ranking (mayor a menor) ===")
    for r in rank_resumes(resumes, job_requirements):
        print(f"{r['name']}: {r['score']}")
