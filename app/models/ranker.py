from pyformlang.fst import FST

def rank_resumes(resumes: list, job_requirements: dict) -> list:
    fst = build_fst(job_requirements)
    for resume in resumes:
        resume["score"] = score_resume(resume, fst)
    return resumes

def build_fst(job_requirements: dict) -> FST:
    return FST() # TODO: Implement this

def score_resume(resume_data: dict, fst: FST) -> int:
    return 0 # TODO: Implement this
