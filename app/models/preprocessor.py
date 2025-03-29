import re

def preprocess_resume(resume_text: str) -> dict:
    name = extract_name(resume_text)
    sections = extract_sections(resume_text)
    contact_info = extract_contact_info(resume_text)

    return {
        "name": name,
        "contact_info": contact_info,
        "education": extract_education(sections.get("education", "")),
        "experience": extract_experience(sections.get("experience", "")),
        "skills": extract_skills(sections.get("skills", ""))
    }

def extract_name(resume_text: str) -> str:
    lines = resume_text.strip().split("\n")
    for line in lines:
        if line.strip() and not re.search(r'@|\+?\d|EDUCATION|EXPERIENCE|SKILLS', line, re.IGNORECASE):
            return line.strip()
    return ""

def extract_sections(resume_text: str) -> dict:
    sections = {"education": "", "experience": "", "skills": ""}
    
    section_pattern = re.split(r'(?i)(EDUCATION|EXPERIENCE|SKILLS):?', resume_text)
    
    for i in range(1, len(section_pattern) - 1, 2):
        section_name = section_pattern[i].strip().lower()
        section_content = section_pattern[i + 1].strip()

        if "education" in section_name:
            sections["education"] = section_content
        elif "experience" in section_name:
            sections["experience"] = section_content
        elif "skills" in section_name:
            sections["skills"] = section_content

    return sections

def extract_contact_info(resume_text: str) -> dict:
    contact_info = {
        "email": re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text),
        "phone": re.findall(r'\+?\d[\d\-\s]+\d', resume_text),
        "linkedin": re.findall(r'https?://www\.linkedin\.com/in/\S+', resume_text)
    }
    contact_info = {k: v[0] if v else "" for k, v in contact_info.items()}
    return contact_info

def extract_skills(text_section: str) -> list:
    return [skill.strip() for skill in re.split(r',|\n', text_section) if skill.strip()]

def extract_education(text_section: str) -> list:
    degrees = re.findall(r'(B\.Sc\.|M\.Sc\.|Ph\.D\.)\s*in\s*([^,]+),\s*(.+)', text_section)
    return [f"{d[0]} in {d[1]}, {d[2]}" for d in degrees]

def extract_experience(text_section: str) -> list:
    jobs = re.findall(r'(.+?),\s*(.+?),\s*(\d{4}-(\d{4}|Present))', text_section)
    return [f"{job[0]} at {job[1]}, {job[2]}" for job in jobs]

# Test with the provided resume text
if __name__ == "__main__":
    resume_text = """
    John Doe
    john.doe@example.com
    +1-234-567-8901
    Education: B.Sc. in Computer Science, XYZ University
    Experience: Software Engineer, ABC Corp, 2019-2024
    Skills: Python, Machine Learning, Flask
    """

    #print(preprocess_resume(resume_text))

    import PyPDF2
    pdf_path = "data/test_resumes/highly-qualified-resume.pdf"
    with open(pdf_path, "rb") as pdf:
        reader = PyPDF2.PdfReader(pdf, strict=False)
        raw_text = ""
        for page in reader.pages:
            raw_text += page.extract_text()

    print("Extracted PDF Text:")
    print(raw_text)
    print("Preprocessed PDF Resume:")
    print(preprocess_resume(raw_text))