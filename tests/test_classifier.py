import unittest
from app.models.classifier import check_requirements, classify_resume
from app.models.validator import validate_summary
from app.models.preprocessor import (
    extract_name,
    extract_sections,
    extract_contact_info,
    extract_skills,
    extract_education,
    extract_experience,
)

class TestClassifier(unittest.TestCase):
    def setUp(self):
        
        self.job_requirements = {
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["Python", "Machine Learning"]
        }

    def test_highly_qualified(self):
        
        resume_data = {
            "name": "John Doe",
            "education": ["B.Sc. in Computer Science"],
            "experience": ["Software Engineer"],
            "skills": ["Python", "Machine Learning"]
        }
        self.assertEqual(check_requirements(resume_data, self.job_requirements), "Highly Qualified")
        classified_resume = classify_resume(resume_data, self.job_requirements)
        self.assertEqual(classified_resume["classification"], "Highly Qualified")

    def test_needs_review(self):
     
        resume_data = {
            "name": "Jane Smith",
            "education": ["B.Sc. in Computer Science"],
            "experience": [],  
            "skills": ["Python"]
        }
        self.assertEqual(check_requirements(resume_data, self.job_requirements), "Needs Review")
        classified_resume = classify_resume(resume_data, self.job_requirements)
        self.assertEqual(classified_resume["classification"], "Needs Review")

    def test_rejected(self):
        
        resume_data = {
            "name": "Alice Johnson",
            "education": [],
            "experience": [],
            "skills": []
        }
        self.assertEqual(check_requirements(resume_data, self.job_requirements), "Rejected")
        classified_resume = classify_resume(resume_data, self.job_requirements)
        self.assertEqual(classified_resume["classification"], "Rejected")

class TestValidator(unittest.TestCase):
    def test_validate_summary(self):
      
        summary_text = "Candidate John Doe with experience in Software Engineering."
        valid, parsed_summary, error = validate_summary(summary_text)
        self.assertTrue(valid)
        self.assertIsNone(parsed_summary)
        self.assertIsNone(error)

class TestPreprocessor(unittest.TestCase):
    def setUp(self):
       
        self.resume_text = """
        John Doe
        john.doe@example.com
        +1-234-567-8901
        Education: B.Sc. in Computer Science, XYZ University
        Experience: Software Engineer, ABC Corp, 2019-2024
        Skills: Python, Machine Learning, Flask
        """

    def test_extract_name(self):
        name = extract_name(self.resume_text)
        self.assertEqual(name, "John Doe")

    def test_extract_sections(self):
        sections = extract_sections(self.resume_text)
        self.assertIn("education", sections)
        self.assertIn("experience", sections)
        self.assertIn("skills", sections)

    def test_extract_contact_info(self):
        contact_info = extract_contact_info(self.resume_text)
        self.assertEqual(contact_info["email"], "john.doe@example.com")
        self.assertIn("234-567-8901", contact_info["phone"])

    def test_extract_skills(self):
        sections = extract_sections(self.resume_text)
        skills_list = extract_skills(sections["skills"])
        self.assertIn("Python", skills_list)
        self.assertIn("Flask", skills_list)

    def test_extract_education(self):
        sections = extract_sections(self.resume_text)
        education_list = extract_education(sections["education"])
        self.assertEqual(len(education_list), 1)
        self.assertIn("B.Sc. in Computer Science", education_list[0])

    def test_extract_experience(self):
        sections = extract_sections(self.resume_text)
        experience_list = extract_experience(sections["experience"])
        self.assertEqual(len(experience_list), 1)
        self.assertIn("Software Engineer at ABC Corp", experience_list[0])

if __name__ == "__main__":
    unittest.main()
