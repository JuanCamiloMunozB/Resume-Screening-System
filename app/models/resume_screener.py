import fitz
from app.models.preprocessor import preprocess_resume
from app.models.classifier import classify_resume
from app.models.ranker import rank_resumes
from app.models.validator import validate_summary

def screen_resumes(job_requirements: dict, resume_paths: list) -> list:
    resumes = []
    for path in resume_paths:
        raw_text = extract_text_from_pdf(path)
        resume_data = preprocess_resume(raw_text)        
        valid, html_visualization, error = validate_summary(str(resume_data).replace("'", "\""))
        resume_data["isValid"] = valid
        
        if valid:
            resume_data = classify_resume(resume_data, job_requirements)
            resume_data["visualization"] = html_visualization
        else:
            resume_data["error"] = error
        print(resume_data["isValid"])
        resumes.append(resume_data)
    
    ranked_resumes = rank_resumes(resumes, job_requirements)
    return ranked_resumes

def extract_text_from_pdf(pdf_path: str) -> str:
    with fitz.open(pdf_path) as pdf:
        raw_text = ""
        for page in pdf:
            raw_text += page.get_text()
    return raw_text