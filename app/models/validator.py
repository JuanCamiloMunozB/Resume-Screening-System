from typing import Tuple, Optional
from textx import metamodel_from_str, metamodel_from_file


RESUME_SUMMARY_GRAMMAR = r'''
ResumeSummary:
    "{" 
        "\"name\"" ":" name=NonEmptyString "," 
        "\"contact_info\"" ":" contact_info=ContactInfo "," 
        "\"education\"" ":" education=NonEmptyStringList "," 
        "\"experience\"" ":" experience=NonEmptyStringList "," 
        "\"skills\"" ":" skills=NonEmptyStringList "," 
        "\"summary\"" ":" summary=NonEmptyString 
    "}"
;

ContactInfo:
    "{" 
        "\"email\"" ":" email=NonEmptyString "," 
        "\"phone\"" ":" phone=NonEmptyString "," 
        "\"linkedin\"" ":" linkedin=NonEmptyString 
    "}"
;

NonEmptyString:
    /"[^"]+"/;


NonEmptyStringList:
    "[" (elements+=NonEmptyString ("," elements+=NonEmptyString)*)? "]"
;
'''

def load_grammar(grammar_file: str = None) -> object:
   
    if grammar_file:
        return metamodel_from_file(grammar_file)
    else:
        return metamodel_from_str(RESUME_SUMMARY_GRAMMAR, ignore_case=True)

def parse_summary(summary_text: str, grammar: object) -> dict:
    
    model = grammar.model_from_str(summary_text)
    parsed = {
        "name": model.name.strip('"'),
        "contact_info": {
            "email": model.contact_info.email.strip('"'),
            "phone": model.contact_info.phone.strip('"'),
            "linkedin": model.contact_info.linkedin.strip('"')
        },
        "education": [elem.strip('"') for elem in model.education.elements] if model.education.elements else [],
        "experience": [elem.strip('"') for elem in model.experience.elements] if model.experience.elements else [],
        "skills": [elem.strip('"') for elem in model.skills.elements] if model.skills.elements else [],
        "summary": model.summary.strip('"')
    }
    return parsed

def generate_visualization(parsed_summary: dict) -> str:
  
    html = f"""
    <div class="info"><strong>Name:</strong> {parsed_summary.get("name", "")}</div>
    <div class="info"><strong>Email:</strong> {parsed_summary.get("contact_info", {}).get("email", "")}</div>
    <div class="info"><strong>Phone:</strong> {parsed_summary.get("contact_info", {}).get("phone", "")}</div>
    <div class="info"><strong>LinkedIn:</strong> <a href="{parsed_summary.get("contact_info", {}).get("linkedin", "#")}" target="_blank">{parsed_summary.get("contact_info", {}).get("linkedin", "")}</a></div>
    <hr>
    <div class="info">
        <strong>Education:</strong>
        <ul>
            {"".join(f"<li>{edu}</li>" for edu in parsed_summary.get("education", []))}
        </ul>
    </div>
    <div class="info">
        <strong>Experience:</strong>
        <ul>
            {"".join(f"<li>{exp}</li>" for exp in parsed_summary.get("experience", []))}
        </ul>
    </div>
    <div class="info">
        <strong>Skills:</strong>
        <ul>
            {"".join(f"<li>{skill}</li>" for skill in parsed_summary.get("skills", []))}
        </ul>
    </div>
    <hr>
    <div><strong>Summary:</strong></div>
    <div class="summary-box mt-3">
        <p>{parsed_summary.get("summary", "")}</p>
    </div>
    """
    return html

def validate_summary(resume_data: dict) -> Tuple[bool, Optional[str], Optional[str]]:
  
    try:
        summary_text = str(resume_data).replace("'", "\"")
        grammar = load_grammar()  
        parsed_summary = parse_summary(summary_text, grammar)
        html_visualization = generate_visualization(parsed_summary)
        return True, html_visualization, None
    except Exception as e:
        return False, None, str(e)


if __name__ == "__main__":
    import PyPDF2
    from preprocessor import preprocess_resume
    import pprint
    pdf_path = "data/test_resumes/highly-qualified-resume.pdf"
    with open(pdf_path, "rb") as pdf:
        reader = PyPDF2.PdfReader(pdf, strict=False)
        raw_text = ""
        for page in reader.pages:
            raw_text += page.extract_text()
    print("Preprocessed PDF Resume:")
    ppr = preprocess_resume(raw_text)
    print(ppr)

    print("Resume Summary:")
    isValid, visualization, error = validate_summary(str(ppr).replace("'", "\""))
    print(f"Is Valid: {isValid}")
    print(f"Error: {error}")
    print("HTML Visualization:")
    print(visualization)
