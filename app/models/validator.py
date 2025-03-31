from typing import Tuple, Optional
from textx import metamodel_from_str, metamodel_from_file


RESUME_SUMMARY_GRAMMAR = r'''
ResumeSummary:
    "{" 
        "\"name\"" ":" name=STRING "," 
        "\"contact_info\"" ":" contact_info=ContactInfo "," 
        "\"education\"" ":" education=StringList "," 
        "\"experience\"" ":" experience=StringList "," 
        "\"skills\"" ":" skills=StringList "," 
        "\"summary\"" ":" summary=STRING 
    "}"
;

ContactInfo:
    "{" 
        "\"email\"" ":" email=STRING "," 
        "\"phone\"" ":" phone=STRING "," 
        "\"linkedin\"" ":" linkedin=STRING 
    "}"
;

StringList:
    "[" (elements+=STRING ("," elements+=STRING)*)? "]"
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
  
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Resume Summary</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; padding: 20px; background-color: #f4f4f4; }}
        .container {{ max-width: 600px; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1); }}
        h1 {{ text-align: center; }}
        .info {{ margin-bottom: 10px; }}
        a {{ color: #0073e6; text-decoration: none; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Resume Summary</h1>
        <div class="info"><strong>Name:</strong> {parsed_summary.get("name", "")}</div>
        <div class="info"><strong>Email:</strong> {parsed_summary.get("contact_info", {}).get("email", "")}</div>
        <div class="info"><strong>Phone:</strong> {parsed_summary.get("contact_info", {}).get("phone", "")}</div>
        <div class="info"><strong>LinkedIn:</strong> <a href="{parsed_summary.get("contact_info", {}).get("linkedin", "#")}" target="_blank">{parsed_summary.get("contact_info", {}).get("linkedin", "")}</a></div>
        <hr>
        <div class="info"><strong>Education:</strong> {", ".join(parsed_summary.get("education", []))}</div>
        <div class="info"><strong>Experience:</strong> {", ".join(parsed_summary.get("experience", []))}</div>
        <div class="info"><strong>Skills:</strong> {", ".join(parsed_summary.get("skills", []))}</div>
        <hr>
        <div><strong>Summary:</strong></div>
        <p>{parsed_summary.get("summary", "")}</p>
    </div>
</body>
</html>"""
    return html

def validate_summary(summary_text: str) -> Tuple[bool, Optional[dict], Optional[str]]:
  
    try:
        grammar = load_grammar()  
        parsed_summary = parse_summary(summary_text, grammar)
        return True, parsed_summary, None
    except Exception as e:
        return False, None, str(e)


if __name__ == "__main__":
    example_summary = '''{
    "name": "John Doe",
    "contact_info": {
        "email": "john.doe@example.com",
        "phone": "+1-234-567-8901",
        "linkedin": "https://www.linkedin.com/in/johndoe"
    },
    "education": ["B.Sc. in Computer Science, XYZ University"],
    "experience": ["Software Engineer at ABC Corp, 2019-2024"],
    "skills": ["Python", "Machine Learning", "Flask"],
    "summary": "Software engineer with 5+ years of experience specializing in backend development, cloud computing, and microservices architecture."
}'''
    valid, parsed, error = validate_summary(example_summary)
    if valid:
        print("Summary is valid!")
        print(parsed)
        html_output = generate_visualization(parsed)
        print("\nGenerated HTML:")
        print(html_output)
    else:
        print("Summary is invalid:", error)
