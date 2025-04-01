import re

def preprocess_resume(resume_text: str) -> dict:
    sections = extract_sections(resume_text)
    return {
        "name": extract_name(resume_text),
        "contact_info": extract_contact_info(sections.get("contact information", "")),
        "education": extract_education(sections.get("education", "")),
        "experience": extract_experience(sections.get("experience", "")),
        "skills": extract_skills(sections.get("skills", "")),
        "summary": extract_summary(sections.get("summary", "")),
    }

def extract_name(resume_text: str) -> str:
    lines = resume_text.strip().split("\n")
    for line in lines:
        if line.strip() and not re.search(r'@|\+?\d|SUMMARY|EDUCATION|EXPERIENCE|SKILLS|CONTACT INFORMATION', line, re.IGNORECASE):
            return line.strip()
    return ""

def extract_sections(resume_text: str) -> dict:
    sections = {"contact information": "", "education": "", "experience": "", "skills": "", "summary": ""}
    section_pattern = re.compile(
        r'(?:^|\n)[ \t]*'  # Match the start of the text or a newline
        r'(SUMMARY|EDUCATION|EXPERIENCE|SKILLS|CONTACT INFORMATION)'  # Match specific section headers
        r'[ \t]*:?[ \t]*(?:\n|$)',  # Allow optional spaces, tabs, and a colon after the header, followed by a newline
        re.IGNORECASE
    )
    matches = list(section_pattern.finditer(resume_text))

    for i, match in enumerate(matches):
        section_name = match.group(1).lower()
        start_pos = match.end()
        end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(resume_text)
        sections[section_name] = resume_text[start_pos:end_pos].strip()

    return sections

def extract_contact_info(text_section: str) -> dict:
    contact_info = {
        "email": re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text_section),
        "phone": re.findall(r'\+?\d[\d\-\s]+\d', text_section),
        "linkedin": re.findall(r'https?://www\.linkedin\.com/in/\S+', text_section)
    }
    contact_info = {k: v[0] if v else "" for k, v in contact_info.items()}
    return contact_info

def extract_skills(text_section: str) -> list:
    return [skill.strip() for skill in re.split(r',|\n', text_section) if skill.strip()]

def extract_education(text_section: str) -> list:
    degrees = re.findall(r'(B\.Sc\.|M\.Sc\.|Ph\.D\.)\s*in\s*([^,]+),\s*(.+)', text_section)
    return [f"{d[0]} in {d[1]}, {d[2]}" for d in degrees]

def extract_experience(text_section: str) -> list:
    text_section = "\n".join(line.strip() for line in text_section.split("\n"))
    jobs = re.findall(r'(.+?),\s*(.+?),\s*(\d{4}-(\d{4}|Present))', text_section)
    return [f"{job[0]}, {job[1]}, {job[2]}" for job in jobs]

def extract_summary(text_section: str) -> str:
    if not text_section.strip():
        return ""

    cleaned_lines = [" ".join(line.split()) for line in text_section.split("\n") if line.strip()]
    return " ".join(cleaned_lines).strip()

if __name__ == "__main__":

    import PyPDF2
    import pprint
    pdf_path = "data/test_resumes/highly-qualified-resume.pdf"
    with open(pdf_path, "rb") as pdf:
        reader = PyPDF2.PdfReader(pdf, strict=False)
        raw_text = ""
        for page in reader.pages:
            raw_text += page.extract_text()

    print("Extracted PDF Text:")
    print(raw_text)
    print("Preprocessed PDF Resume:")
    ppr = preprocess_resume(raw_text)
    print(ppr)
    pprint.pprint(ppr)