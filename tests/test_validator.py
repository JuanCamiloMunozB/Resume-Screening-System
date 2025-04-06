import pytest
import json
from app.models.validator import load_grammar, parse_summary, generate_visualization, validate_summary


@pytest.fixture
def valid_summary_text():
    return '''
    {
        "name": "Alice Smith",
        "contact_info": {
            "email": "alice@example.com",
            "phone": "123-456-7890",
            "linkedin": "https://linkedin.com/in/alicesmith"
        },
        "education": ["B.Sc. in Computer Science", "M.Sc. in AI"],
        "experience": ["Software Engineer at XYZ", "Data Scientist at ABC"],
        "skills": ["Python", "Machine Learning", "Data Analysis"],
        "summary": "Experienced software developer and data scientist."
    }
    '''




def test_valid_parse_structure(valid_summary_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_summary_text, grammar)
    assert parsed["name"] == "Alice Smith"
    assert isinstance(parsed["education"], list)
    assert "Python" in parsed["skills"]


def test_html_visualization_contains_info(valid_summary_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_summary_text, grammar)
    html = generate_visualization(parsed)
    assert "<strong>Name:</strong> Alice Smith" in html
    assert "<li>Python</li>" in html
    assert "Machine Learning" in html


def test_validation_success(valid_summary_text):
    summary_dict = json.loads(valid_summary_text)
    valid, html, error = validate_summary(summary_dict)
    assert valid
    assert html is not None
    assert error is None


def test_validation_fails_on_missing_contact():
    invalid_resume = {
        "name": "John Doe",
        "contact_info": {
            "email": "john@example.com"
        },
        "education": ["B.Sc."],
        "experience": ["Engineer"],
        "skills": ["Python"],
        "summary": "Test case"
    }
    valid, html, error = validate_summary(invalid_resume)
    assert not valid
    assert html is None
    assert error is not None


def test_empty_summary_field(valid_summary_text):
    data = json.loads(valid_summary_text)
    data["summary"] = ""
    valid, html, error = validate_summary(data)
    assert not valid
    assert html is None
    assert error is not None


def test_empty_skills_still_valid(valid_summary_text):
    data = json.loads(valid_summary_text)
    data["skills"] = []
    valid, html, error = validate_summary(data)
    assert valid is True 
    assert html is not None


def test_strip_quotes_in_summary(valid_summary_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_summary_text, grammar)
    assert not parsed["name"].startswith('"')
    assert not parsed["name"].endswith('"')


def test_education_order_preserved(valid_summary_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_summary_text, grammar)
    assert parsed["education"][0] == "B.Sc. in Computer Science"
    assert parsed["education"][1] == "M.Sc. in AI"


def test_html_structure_consistency(valid_summary_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_summary_text, grammar)
    html = generate_visualization(parsed)
    assert html.count("<ul>") == 3  
    assert html.count("</ul>") == 3
    assert html.count("<li>") == len(parsed["education"]) + len(parsed["experience"]) + len(parsed["skills"])
