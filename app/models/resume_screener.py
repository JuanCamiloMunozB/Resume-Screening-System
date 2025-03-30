import fitz
from app.models.preprocessor import preprocess_resume
from app.models.classifier import classify_resume
from app.models.ranker import rank_resumes
from app.models.validator import validate_summary

def screen_resumes(job_requirements: dict, resume_paths: list) -> list:
    resumes = []
    for path in resume_paths:
        raw_text = extract_text_from_pdf(path)
        print(raw_text)
        resume_data = preprocess_resume(raw_text)
        print(job_requirements)
        print(resume_data)
        resume_data = classify_resume(resume_data, job_requirements)
        
        # Ensure a summary exists. If not, create a dummy one.
        if "summary" not in resume_data or not resume_data["summary"]:
            resume_data["summary"] = (
                f"Candidate {resume_data.get('name', 'Unknown')} with experience in "
                f"{', '.join(resume_data.get('experience', []))}."
            )
        
        # Validate summary (for demonstration, we ignore the parsed output).
        valid, parsed_summary, error = validate_summary(resume_data["summary"])
        resume_data["summary_validation"] = valid
        
        resumes.append(resume_data)
    
    # Rank all resumes.
    ranked_resumes = rank_resumes(resumes, job_requirements)
    
    # Sort resumes by score in descending order.
    ranked_resumes.sort(key=lambda x: x.get("score", 0), reverse=True)
    return ranked_resumes

def extract_text_from_pdf(pdf_path: str) -> str:
    with fitz.open(pdf_path) as pdf:
        raw_text = ""
        for page in pdf:
            raw_text += page.get_text()
    return raw_text