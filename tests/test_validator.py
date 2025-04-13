import pytest
from app.models.validator import load_grammar, parse_summary, generate_visualization, validate_summary


@pytest.fixture
def valid_resume_text():
    return (
        "Son Goku is a proactive and organized software engineer. "
        "Holding Master of Science in Artificial Intelligence from Stanford University, "
        "Bachelor of Science in Computer Science from Tokyo University. "
        "He is a senior engineer that has accumulated 5 years of experience at ABC Corp, "
        "DEF Tech, GHI Innovations. "
        "His strengths lie in Python programming, machine learning, web development with Flask. "
        "He can be reached at goku@kamehouse.com, 234-567-8901, or via LinkedIn at linkedin.com/in/son-goku."
    )


def test_valid_parse_structure(valid_resume_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_resume_text, grammar)
    assert parsed["name"] == "Son Goku"
    assert isinstance(parsed["education"], list)
    assert "Python programming" in parsed["skills"]
    assert parsed["experience"]["years"] == "5"


def test_html_visualization_contains_info(valid_resume_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_resume_text, grammar)
    html = generate_visualization(parsed)
    assert "<strong>Name:</strong> Son Goku" in html
    assert "<li>Python programming</li>" in html
    assert "machine learning" in html
    assert "LinkedIn" in html


def test_validation_success(valid_resume_text):
    valid, html, error = validate_summary(valid_resume_text)
    assert valid
    assert html is not None
    assert error is None


def test_validation_fails_on_missing_name():
    invalid_resume = (
        "is a proactive and organized software engineer. "
        "Holding Master of Science in Artificial Intelligence from Stanford University, "
        "Bachelor of Science in Computer Science from Tokyo University. "
        "He is a senior engineer with 5 years of experience at ABC Corp. "
        "His strengths lie in Python programming. "
        "He can be reached at goku@kamehouse.com, 234-567-8901."
    )
    valid, html, error = validate_summary(invalid_resume)
    assert not valid
    assert html is None
    assert error is not None


def test_validation_fails_on_missing_contact():
    invalid_resume = (
        "Son Goku is a proactive and organized software engineer. "
        "Holding Master of Science in Artificial Intelligence from Stanford University. "
        "He is a senior engineer with 5 years of experience at ABC Corp. "
        "His strengths lie in Python programming. "
        "He can be reached at, 234-567-8901, or via LinkedIn at linkedin.com/in/son-goku."
    )
    valid, html, error = validate_summary(invalid_resume)
    assert not valid
    assert html is None
    assert error is not None




def test_strip_quotes_in_summary(valid_resume_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_resume_text, grammar)
    assert not parsed["name"].startswith('"')
    assert not parsed["name"].endswith('"')


def test_education_order_preserved(valid_resume_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_resume_text, grammar)
    assert parsed["education"][0] == "Master of Science in Artificial Intelligence from Stanford University"
    assert parsed["education"][1] == "Bachelor of Science in Computer Science from Tokyo University"



def test_html_structure_consistency(valid_resume_text):
    grammar = load_grammar()
    parsed = parse_summary(valid_resume_text, grammar)
    html = generate_visualization(parsed)
    assert html.count("<ul>") == 3  
    assert html.count("</ul>") == 3
    assert html.count("<li>") == len(parsed["education"]) + len(parsed["experience"]["companies"]) + len(parsed["skills"])


def test_validation_fails_on_missing_experience():
    summary = (
        "Son Goku is a proactive engineer. "
        "Holding Master of Science in AI from Stanford. "
        "His strengths lie in Python and Flask. "
        "He can be reached at goku@kamehouse.com, 234-567-8901, or via LinkedIn at linkedin.com/in/goku."
    )
    valid, html, error = validate_summary(summary)
    assert not valid
    assert html is None
    assert error is not None




def test_validation_with_typo_in_email():
    summary = (
        "Son Goku is a proactive engineer. "
        "Holding Master of Science in AI from Stanford. "
        "He is a senior engineer that has accumulated 5 years of experience at ABC Corp. "
        "His strengths lie in Python and Flask. "
        "He can be reached at goku[at]kamehouse.com, 234-567-8901, or via LinkedIn at linkedin.com/in/goku."
    )
    valid, html, error = validate_summary(summary)
    assert not valid


def test_validation_with_nonstandard_phone_format():
    summary = (
        "Son Goku is a proactive engineer. "
        "Holding Master of Science in AI from Stanford. "
        "He is a senior engineer that has accumulated 5 years of experience at ABC Corp. "
        "His strengths lie in Python and Flask. "
        "He can be reached at goku@kamehouse.com, (234)567-8901, or via LinkedIn at linkedin.com/in/goku."
    )
    valid, html, error = validate_summary(summary)
    assert valid


def test_validation_with_uppercase_linkedin():
    summary = (
        "Son Goku is a proactive engineer. "
        "Holding Master of Science in AI from Stanford. "
        "He is a senior engineer that has accumulated 5 years of experience at ABC Corp. "
        "His strengths lie in Python and Flask. "
        "He can be reached at goku@kamehouse.com, 234-567-8901, or via LinkedIn at LINKEDIN.COM/IN/GOKU."
    )
    valid, html, error = validate_summary(summary)
    assert valid




def test_summary_with_duplicate_skills():
    summary = (
        "Son Goku is a proactive engineer. "
        "Holding Bachelor of Science in Engineering from Tokyo University. "
        "He is a senior engineer that has accumulated 5 years of experience at Capsule Corp. "
        "His strengths lie in Python, Python, Flask, Flask. "
        "He can be reached at goku@kamehouse.com, 234-567-8901, or via LinkedIn at linkedin.com/in/goku."
    )
    valid, html, error = validate_summary(summary)
    assert valid


