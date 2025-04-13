import pytest
import re
from typing import Dict, List
import sys
from io import StringIO
from app.models.preprocessor import (
    preprocess_resume,
    extract_name,
    extract_sections,
    extract_contact_info,
    extract_skills,
    extract_education,
    extract_experience
)

def test_extract_simple_name():
    resume_text = "John Doe\nemail@example.com\nSkills: Python"
    expected_name = "John Doe"
    
    result = extract_name(resume_text)
    
    assert result == expected_name

def test_extract_name_with_title():
    resume_text = "Dr. Jane Smith\nPhone: 123-456-7890"
    expected_name = "Dr. Jane Smith"
    
    result = extract_name(resume_text)
    
    assert result == expected_name

def test_extract_name_not_found():
    resume_text = "EDUCATION: BSc\nEXPERIENCE: None\n+123456789"
    expected_name = ""
    
    result = extract_name(resume_text)
    
    assert result == expected_name

def test_extract_name_ignore_keywords():
    resume_text = "PROFILE\nMaria Garcia\nemail@example.com"
    expected_name = "PROFILE"
    
    result = extract_name(resume_text)
    
    assert result == expected_name

def test_extract_all_sections():
    resume_text = """
    Name
    CONTACT INFORMATION:
    +1-234-567-8901
    SUMMARY: 
    Experienced developer with a focus on Python.
    EDUCATION:
    BSc in CS
    EXPERIENCE:
    Developer, Company, 2020-2023
    SKILLS:
    Python, Java
    """
    expected_sections = {
        "contact information": "+1-234-567-8901",
        "summary": "Experienced developer with a focus on Python.",
        "education": "BSc in CS",
        "experience": "Developer, Company, 2020-2023",
        "skills": "Python, Java"
    }
    
    result = extract_sections(resume_text)
    
    assert result == expected_sections

def test_extract_missing_sections():
    resume_text = """
    Name
    EDUCATION: 
    BSc in CS
    SKILLS: 
    Python, Java
    """
    expected_sections = {
        "contact information": "",
        "summary": "",
        "education": "BSc in CS",
        "experience": "",
        "skills": "Python, Java"
    }
    
    result = extract_sections(resume_text)
    
    assert result == expected_sections

def test_extract_case_insensitive_sections():
    resume_text = """
    Name
    Education: 
    BSc in CS
    experience: 
    Developer, Company, 2020-2023
    Skills: 
    Python, Java
    """
    expected_sections = {
        "contact information": "",
        "summary": "",
        "education": "BSc in CS",
        "experience": "Developer, Company, 2020-2023",
        "skills": "Python, Java"
    }
    
    result = extract_sections(resume_text)
    
    assert result == expected_sections

def test_extract_with_optional_colon():
    resume_text = """
    Name
    EDUCATION 
    BSc in CS
    EXPERIENCE 
    Developer, Company, 2020-2023
    SKILLS 
    Python, Java
    """
    expected_sections = {
        "contact information": "",
        "summary": "",
        "education": "BSc in CS",
        "experience": "Developer, Company, 2020-2023",
        "skills": "Python, Java"
    }
    
    result = extract_sections(resume_text)
    
    assert result == expected_sections

def test_extract_all_contact_info():
    resume_text = """
    John Doe
    john.doe@example.com
    +1-234-567-8901
    https://www.linkedin.com/in/johndoe
    """
    expected_contact_info = {
        "email": "john.doe@example.com",
        "phone": "+1-234-567-8901",
        "linkedin": "https://www.linkedin.com/in/johndoe"
    }
    
    result = extract_contact_info(resume_text)
    
    assert result == expected_contact_info

def test_extract_missing_contact_info():
    resume_text = """
    John Doe
    john.doe@example.com
    """
    expected_contact_info = {
        "email": "john.doe@example.com",
        "phone": "",
        "linkedin": ""
    }
    
    result = extract_contact_info(resume_text)
    
    assert result == expected_contact_info

def test_extract_multiple_emails_first_only():
    resume_text = """
    John Doe
    personal@example.com
    work@company.com
    """
    expected_contact_info = {
        "email": "personal@example.com",
        "phone": "",
        "linkedin": ""
    }
    
    result = extract_contact_info(resume_text)
    
    assert result == expected_contact_info

def test_extract_different_phone_formats():
    resume_text = """
    John Doe
    john.doe@example.com
    Phone: 123 456 7890
    """
    expected_contact_info = {
        "email": "john.doe@example.com",
        "phone": "123 456 7890",
        "linkedin": ""
    }
    
    result = extract_contact_info(resume_text)
    
    assert result == expected_contact_info

def test_extract_comma_separated_skills():
    skills_section = "Python, Java, SQL, Machine Learning"
    expected_skills = ["Python", "Java", "SQL", "Machine Learning"]
    
    result = extract_skills(skills_section)
    
    assert result == expected_skills

def test_extract_newline_separated_skills():
    skills_section = """Python
    Java
    SQL
    Machine Learning"""
    expected_skills = ["Python", "Java", "SQL", "Machine Learning"]
    
    result = extract_skills(skills_section)
    
    assert result == expected_skills

def test_extract_mixed_format_skills():
    skills_section = """Python, Java
    SQL, Machine Learning"""
    expected_skills = ["Python", "Java", "SQL", "Machine Learning"]
    
    result = extract_skills(skills_section)
    
    assert result == expected_skills

def test_extract_empty_skills():
    skills_section = ""
    expected_skills = []
    
    result = extract_skills(skills_section)
    
    assert result == expected_skills

def test_extract_single_degree():
    education_section = "B.Sc. in Computer Science, XYZ University"
    expected_education = ["B.Sc. in Computer Science, XYZ University"]
    
    result = extract_education(education_section)
    
    assert result == expected_education

def test_extract_multiple_degrees():
    education_section = """
    B.Sc. in Computer Science, XYZ University
    M.Sc. in Data Science, ABC University
    Ph.D. in Machine Learning, DEF University
    """
    expected_education = [
        "B.Sc. in Computer Science, XYZ University",
        "M.Sc. in Data Science, ABC University",
        "Ph.D. in Machine Learning, DEF University"
    ]
    
    result = extract_education(education_section)
    
    assert result == expected_education

def test_extract_no_degrees():
    education_section = "Self-taught programmer, Coursera certifications"
    expected_education = []
    
    result = extract_education(education_section)
    
    assert result == expected_education

def test_extract_degrees_with_extra_text():
    education_section = """
    Education history:
    B.Sc. in Computer Science, XYZ University
    Additional courses in ML and AI
    """
    expected_education = ["B.Sc. in Computer Science, XYZ University"]
    
    result = extract_education(education_section)
    
    assert result == expected_education

def test_extract_single_job():
    experience_section = "Software Engineer, ABC Corp, 2019-2024"
    expected_experience = ["Software Engineer, ABC Corp, 2019-2024"]
    
    result = extract_experience(experience_section)
    
    assert result == expected_experience

def test_extract_multiple_jobs():
    experience_section = """
    Software Engineer, ABC Corp, 2019-2024
    Junior Developer, XYZ Inc, 2017-2019
    Intern, Tech Solutions, 2016-2017
    """

    expected_experience = [
        "Software Engineer, ABC Corp, 2019-2024",
        "Junior Developer, XYZ Inc, 2017-2019",
        "Intern, Tech Solutions, 2016-2017"
    ]
    
    result = extract_experience(experience_section)
    
    assert result == expected_experience

def test_extract_present_job():
    experience_section = "Software Engineer, ABC Corp, 2019-Present"
    expected_experience = ["Software Engineer, ABC Corp, 2019-Present"]
    
    result = extract_experience(experience_section)
    
    assert result == expected_experience

def test_extract_no_jobs():
    experience_section = "No prior work experience"
    expected_experience = []
    
    result = extract_experience(experience_section)
    
    assert result == expected_experience

def test_full_resume_processing():
    resume_text = """
    John Doe

    CONTACT INFORMATION:
    john.doe@example.com
    +1-234-567-8901
    https://www.linkedin.com/in/johndoe

    SUMMARY:
    Experienced developer with a focus on Python.
    
    EDUCATION: 
    B.Sc. in Computer Science, XYZ University
    
    EXPERIENCE: 
    Software Engineer, ABC Corp, 2019-2024
    
    SKILLS: 
    Python, Machine Learning, Flask
    """
    expected_result = {
        "name": "John Doe",
        "contact_info": {
            "email": "john.doe@example.com",
            "phone": "+1-234-567-8901",
            "linkedin": "https://www.linkedin.com/in/johndoe"
        },
        "education": ["B.Sc. in Computer Science, XYZ University"],
        "experience": ["Software Engineer, ABC Corp, 2019-2024"],
        "skills": ["Python", "Machine Learning", "Flask"],
        "summary": "Experienced developer with a focus on Python."
    }
    
    result = preprocess_resume(resume_text)
    
    assert result == expected_result

def test_resume_with_missing_sections():
    resume_text = """
    John Doe

    CONTACT INFORMATION:
    john.doe@example.com
    
    EDUCATION: 
    B.Sc. in Computer Science, XYZ University
    
    SKILLS: 
    Python, Machine Learning, Flask
    """
    expected_result = {
        "name": "John Doe",
        "contact_info": {
            "email": "john.doe@example.com",
            "phone": "",
            "linkedin": ""
        },
        "education": ["B.Sc. in Computer Science, XYZ University"],
        "experience": [],
        "skills": ["Python", "Machine Learning", "Flask"],
        "summary": ""
    }
    
    result = preprocess_resume(resume_text)
    
    assert result == expected_result

def test_resume_from_pdf():
    import fitz
    pdf_path = "data/test_resumes/valid-summary-resume.pdf"
    with fitz.open(pdf_path) as pdf:
        raw_text = ""
        for page in pdf:
            raw_text += page.get_text()

    expected_result = {
        'name': 'SON GOKU',
        'contact_info': {
            'email': 'goku@kamehouse.com',
            'phone': '+1-234-567-8901',
            'linkedin': 'https://www.linkedin.com/in/son-goku'
        },
        'education': [
            'M.Sc. in Artificial Intelligence, Stanford University, 2021-2023',
            'B.Sc. in Computer Science, XYZ University, 2017-2021'
        ],
        'experience': [
            'Senior Software Engineer, ABC Corp, 2023-Present',
            'Software Engineer, DEF Tech, 2021-2023',
            'Intern, GHI Innovations, 2020-2021'
        ],
        'skills': ['Python', 'Machine Learning', 'Flask'],
        'summary': 'Son Goku is a proactive and organized software engineer. Holding Master of Science in Artificial Intelligence from Stanford University, Bachelor of Science in Computer Science from Tokyo University. He is a senior engineer that has accumulated 5 years of experience at ABC Corp, DEF Tech, GHI Innovations. His strengths lie in Python programming, machine learning, web development with Flask. He can be reached at goku@kamehouse.com, 234-567-8901, or via LinkedIn at linkedin.com/in/son-goku.'
    }

    result = preprocess_resume(raw_text)

    assert result == expected_result

