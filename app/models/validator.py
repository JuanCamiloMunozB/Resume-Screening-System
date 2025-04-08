from typing import Tuple, Optional
from textx import metamodel_from_str

RESUME_SUMMARY_GRAMMAR = r'''
ResumeSummary:
    sentences+=Sentence+
;

Sentence:
      NameSentence
    | EducationSentence
    | ExperienceSentence
    | SkillsSentence
    | ContactSentence
;

NameSentence:
    fullName=FULLNAME "is a" descriptor=Descriptor "."
;

EducationSentence:
    "Holding" education+=EducationItem ("," education+=EducationItem)* "."
;

EducationItem:
    degree=DEGREE "in" field=FIELD "from" institution=INSTITUTION
;

ExperienceSentence:
    pronoun=PRONOUN "is a" level=LEVEL "engineer that has accumulated" years=YEARS "years of experience at" experience+=ExperienceItem ("," experience+=ExperienceItem)* "."
;

ExperienceItem:
    company=COMPANY
;

SkillsSentence:
    possessive=POSSESSIVE "strengths lie in" skills+=SKILL ("," skills+=SKILL)* "."
;

ContactSentence:
    pronoun=PRONOUN "can be reached at" email=EMAIL "," phone=PHONE "," "or via LinkedIn at" linkedin=LINKEDIN "."
;

Descriptor: /[^.]+?(?=\.)/;

FULLNAME: /[A-Z][a-zA-Z]*( [A-Z][a-zA-Z]*)+(?=\s*is)/;
DEGREE: /(?:Master(?:s|'s)?(?: of (?:Science|Arts|Engineering|Business))?|Bachelor(?:s|'s)?(?: of (?:Science|Arts|Engineering|Business))?|PhD|Doctorate|Associate(?:s|'s)?)/;
FIELD: /[A-Za-z0-9]+([ -][A-Za-z0-9]+)*(?=\s*from)/;
INSTITUTION: /[A-Za-z0-9]+([ -][A-Za-z0-9]+)*/;
LEVEL: /trainee|junior|mid-level|senior|lead|principal/;
YEARS: /\d+(?:\.\d+)?/;
COMPANY: /[^,\.;]*/;
SKILL: /[^,\.;]*/;
EMAIL: /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/;
PHONE: /(?:\+\d{1,3}[ -]?)?(?:\(\d{3}\)|\d{3})[ -]?\d{3}[ -]?\d{4}/;
LINKEDIN: /(?:www\.)?linkedin\.com\/in\/[A-Za-z0-9_-]+/;
PRONOUN: /(?:He|She)/;
POSSESSIVE: /(?:His|Her)/;
'''

def load_grammar() -> object:
    return metamodel_from_str(RESUME_SUMMARY_GRAMMAR, ignore_case=True)

def parse_summary(summary_text: str, grammar: object) -> dict:
    model = grammar.model_from_str(summary_text)

    name_sentence = next((s for s in model.sentences if hasattr(s, 'fullName')), None)
    contact_sentence = next((s for s in model.sentences if hasattr(s, 'email')), None)

    education_list = []
    for s in model.sentences:
        if hasattr(s, 'education'):
            for item in s.education:
                education_item = f"{item.degree} in {item.field} from {item.institution}"
                education_list.append(education_item.strip())

    for s in model.sentences:
        if hasattr(s, 'experience'):
            level = s.level.strip() if hasattr(s, 'level') else ""
            years = s.years.strip() if hasattr(s, 'years') else ""
            companies = [exp.company.strip() for exp in s.experience]

    skills_list = []
    for s in model.sentences:
        if hasattr(s, 'skills'):
            for item in s.skills:
                skills_list.append(item.strip())

    parsed = {
        "name": name_sentence.fullName if name_sentence else "",
        "descriptor": name_sentence.descriptor.strip() if name_sentence else "",
        "contact_info": {
            "email": contact_sentence.email if contact_sentence else "",
            "phone": contact_sentence.phone if contact_sentence else "",
            "linkedin": contact_sentence.linkedin if contact_sentence else ""
        },
        "education": education_list,
        "experience": {
            "level": level,
            "years": years,
            "companies": companies
        },
        "skills": skills_list,
        "summary": summary_text
    }
    return parsed

def generate_visualization(parsed_summary: dict) -> str:
    html = f"""
    <div class="info"><strong>Name:</strong> {parsed_summary.get("name", "")}</div>
    <div class="info"><strong>Descriptor:</strong> {parsed_summary.get("descriptor", "")}</div>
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
        <p>{parsed_summary['experience']['level']} with {parsed_summary['experience']['years']} years of experience at:</p>
        <ul>
            {"".join(f"<li>{exp}</li>" for exp in parsed_summary.get("experience", []).get("companies", []))}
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

def validate_summary(summary_text: str) -> Tuple[bool, Optional[str], Optional[str]]:
    try:
        grammar = load_grammar()
        parsed = parse_summary(summary_text, grammar)
        html = generate_visualization(parsed)
        return True, html, None
    except Exception as e:
        return False, None, str(e)

if __name__ == '__main__':
    sample_resume = "Son Goku is a proactive and organized software engineer. " \
    "Holding Master of Science in Artificial Intelligence from Stanford University, Bachelor of Science in Computer Science from Tokyo University." \
    "He is a senior engineer that has accumulated 5 years of experience at ABC Corp, DEF Tech, GHI Innovations. " \
    "His strengths lie in Python programming, machine learning, web development with Flask." \
    "He can be reached at goku@kamehouse.com, 234-567-8901, or via LinkedIn at linkedin.com/in/son-goku."
    is_valid, html, error = validate_summary(sample_resume)

    if is_valid:
        print("Summary is valid!\n")
        print(html)
    else:
        print("Summary validation failed:\n", error)
