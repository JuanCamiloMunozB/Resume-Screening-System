# **Test Design Document**

## **1. Introduction**

This Test Design Document outlines the comprehensive testing approach for validating the functionality and reliability of the Resume Screening System. It includes test objectives, environment setup, scenarios, and test cases applicable to the system’s core modules, with flexibility to accommodate future module expansions (e.g., ranking, classification, grammar validation).

## **2. Test Objectives**

- To validate the correctness and completeness of resume preprocessing (e.g., extraction of contact info, skills, education, experience).
- To test edge cases such as missing fields, malformed input, and diverse section formats.

## **3. Scope**

### **In-Scope:**
- Testing resume parsing and preprocessing with regex (`preprocessor.py`).
- FST-based rankings (`ranker.py`)
- DFA-based classification (`classifier.py`)
- CFG-based summary validation (`validator.py`)

## **4. Test Environment**

| Component              | Details                                 |
|------------------------|-----------------------------------------|
| Operating System       | Linux / Windows / macOS                 |
| Python Version         | 3.10+                                   |
| Test Framework         | Pytest                                  |
| Dependencies           | `pymupdf`, `re`, `textx`, `pyformlang`  |
| Data Directory         | `data/test_resumes/`                    |

## **5. Test Scenarios**

### **5.1 Resume Preprocessing**

| ID     | Scenario Description                            |
|--------|--------------------------------------------------|
| TS-01  | Extracting name from resume header              |
| TS-02  | Parsing contact information from various layouts|
| TS-03  | Extracting section content using flexible headers|
| TS-04  | Handling missing or optional sections           |
| TS-05  | Extracting structured skills, education, and experience |
| TS-06  | Processing resumes with inconsistent formatting |
| TS-07  | Full resume preprocessing and validation        |
| TS-08  | PDF resume parsing and integration              |


### **5.2 Resume Classification**

| ID     | Scenario Description                                                                 |
|--------|----------------------------------------------------------------------------------------|
| TS-01  | Full Match Classification                             |
| TS-02  | Partial Matches                                            |
| TS-03  | Single Section Present|
| TS-04  | Rejection Cases |


### **5.3 Resume Ranking**
| ID     | Scenario Description                     |
|--------|------------------------------------------|
| TS-01  | Build FST with single skill requirement  |
| TS-02  | Build FST with multiple categories       |
| TS-03  | Verify epsilon transitions               |
| TS-04  | Validate state transitions               |
| TS-05  | Full match scoring                       |
| TS-06  | Partial match scoring                    |
| TS-07  | Case-insensitive matching                |
| TS-08  | Substring matching                       |
| TS-09  | Empty resume fields                      |
| TS-10  | Basic ranking order                      |
| TS-11  | Handling tie scores                      |
| TS-12  | Empty input handling                     |
| TS-13  | Single resume input                      |



### **5.4 Resume Validation**

| ID     | Scenario Description                                                                 |
|--------|----------------------------------------------------------------------------------------|
| TS-01  | Parse a well-structured resume and validate presence of all fields                   |
| TS-02  | Generate HTML from valid parsed summary and check for correct content                |
| TS-03  | Fail validation when NameSentence is missing                                       |
| TS-04  | Fail validation when ContactSentence is missing                                    |
| TS-05  | Ensure order of education entries is preserved                                       |
| TS-06  | Validate input with alternative but valid formats (e.g., case/format variations)     |
| TS-07  | Detect errors when experience information is missing                                 |
| TS-08  | Handle duplicate skills gracefully and validate consistent parsing                   |


## **6. Test Cases**

### **Module: preprocessor.py**

#### **Test Case Group: Name Extraction**

| TC-ID   | Description                                | Input Data                       | Expected Output   |
|---------|--------------------------------------------|----------------------------------|-------------------|
| TC-01.1 | Simple full name extraction                | "John Doe..."                    | "John Doe"        |
| TC-01.2 | Title in name                              | "Dr. Jane Smith..."              | "Dr. Jane Smith"  |
| TC-01.3 | No name present                            | Resume with sections only        | ""                |

#### **Test Case Group: Section Parsing**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-02.1 | All major sections present                 | Resume with all headers          | Dict with all section values            |
| TC-02.2 | Case-insensitive headers                   | Lowercase/mixed-case headers     | Correct section values                  |
| TC-02.3 | Headers without colon                      | "EDUCATION" instead of "EDUCATION:" | Correct section mapping             |

#### **Test Case Group: Contact Info Extraction**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-03.1 | Full contact details                       | Resume with email, phone, LinkedIn | All fields populated                 |
| TC-03.2 | Partial contact info                       | Email only                       | Missing fields set as empty             |
| TC-03.3 | Multiple emails                            | Two email addresses              | First email captured                    |
| TC-03.4 | Phone in varied format                     | "Phone: 123 456 7890"            | Correct phone number extracted          |

#### **Test Case Group: Skills Extraction**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-04.1 | Comma-separated list                       | "Python, Java..."                | List of skills                          |
| TC-04.2 | Newline-separated skills                   | "Python\nJava..."                | List of skills                          |
| TC-04.3 | Mixed format                               | "Python, Java\nSQL..."           | List of skills                          |
| TC-04.4 | Empty skills section                       | ""                               | []                                      |

#### **Test Case Group: Education Extraction**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-05.1 | Single degree                              | "BSc in CS, XYZ University"      | List with one item                      |
| TC-05.2 | Multiple degrees                           | Multiple degrees listed          | List with all degrees                   |
| TC-05.3 | No formal degrees                          | Online course references         | []                                      |
| TC-05.4 | Degree with extra text                     | "Education history:\nBSc..."     | Only degree returned                    |

#### **Test Case Group: Experience Extraction**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-06.1 | Single job entry                           | "Software Engineer..."           | List with one entry                     |
| TC-06.2 | Multiple jobs                              | Multiple entries                 | List with all experiences               |
| TC-06.3 | 'Present' format                           | "2020-Present"                   | Proper handling                         |
| TC-06.4 | No experience                              | "No prior experience"            | []                                      |

#### **Test Case Group: Full Resume Processing**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-07.1 | All fields present                         | Formatted resume text            | Dictionary with extracted data          |
| TC-07.2 | Missing optional sections                  | Resume with some fields absent   | Missing fields populated with defaults  |

#### **Test Case Group: PDF Integration**

| TC-ID   | Description                                | Input Data                       | Expected Output                         |
|---------|--------------------------------------------|----------------------------------|-----------------------------------------|
| TC-08.1 | Parse real PDF                             | "valid-summary-resume.pdf"    | Dictionary with extracted data          |





### **Module: classifier.py**

#### **Test Case Group: Full Match Classification**

| TC-ID     | Description                                  | Input Data                                                                                   | Expected Output       |
|-----------|----------------------------------------------|----------------------------------------------------------------------------------------------|-----------------------|
| TC-01.1 | Fully matches all job requirements           | B.Sc. in CS, Software Engineer, Python + Machine Learning + Flask                           | "Highly Qualified"    |
| TC-01.2 | Skills match with case variation             | B.Sc. in CS, Software Engineer, python + MACHINE LEARNING + flask                           | "Highly Qualified"    |



#### **Test Case Group: Partial Matches**

| TC-ID     | Description                                           | Input Data                                                                                   | Expected Output       |
|-----------|-------------------------------------------------------|----------------------------------------------------------------------------------------------|-----------------------|
| TC-02.1 | Partial: experience is insufficient                   | B.Sc. in CS, Intern at Tech Company, Python + Machine Learning + Flask                       | "Needs Review"        |
| TC-02.2 | Partial: invalid education, valid experience/skills   | Bachelor of Arts in Literature, Software Engineer, Python + Machine Learning + Flask        | "Needs Review"        |
| TC-02.3 | Partial: typo in one skill                            | B.Sc. in CS, Software Engineer, Pyhton + Machine Learning + Flask                            | "Needs Review"        |
| TC-02.4 | Partial: no skills, valid exp and edu                 | B.Sc. in CS, Software Engineer, []                                                           | "Needs Review"        |
| TC-02.5 | Partial: no experience, valid edu and skills          | B.Sc. in CS, [], Python + Machine Learning + Flask                                           | "Needs Review"        |
| TC-02.6 | Partial: valid exp and edu, partial match in skills   | B.Sc. in CS, Software Engineer, Python + Excel                                               | "Needs Review"        |
| TC-02.7 | Partial: similar education string                     | Bachelor in Computing, Software Engineer, Python + Machine Learning + Flask                 | "Needs Review"        |



#### **Test Case Group: Single Section Present**

| TC-ID     | Description                           | Input Data                                             | Expected Output       |
|-----------|---------------------------------------|--------------------------------------------------------|-----------------------|
| TC-03.1| Only education present                | B.Sc. in CS, [], []                                    | "Needs Review"        |
| TC-03.2| Only skills present                   | [], [], Python + Machine Learning + Flask              | "Needs Review"        |
|TC-03.3 | Only experience present               | [], Software Engineer, []                              | "Needs Review"        |



#### **Test Case Group: Rejection Cases**

| TC-ID     | Description                           | Input Data                                                              | Expected Output       |
|-----------|---------------------------------------|-------------------------------------------------------------------------|-----------------------|
| TC-04.1| Completely empty resume               | [], [], []                                                              | "Rejected"            |
| TC-04.2 | Irrelevant education, exp, and skills | Dance Certification, Actor, Singing + Public Speaking                   | "Rejected"            |
| TC-04.3 | No match in any category              | High School, Salesperson, Communication + Teamwork                      | "Rejected"            |


### **Module: ranker.py**
#### **Test Case Group: FST Construction**

| TC-ID   | Description                                | Input Data                       | Expected Output   |
|---------|--------------------------------------------|----------------------------------|-------------------|
| TC-01.1 | Single skill FST construction              | {"skills": ["Python"]}           | Valid FST with Python transition |
| TC-01.2 | Multi-category FST construction            | Full job requirements            | FST with all expected transitions |
| TC-01.3 | Epsilon transition verification            | Any job requirements             | FST contains epsilon fallbacks |
| TC-01.4 | Weight application verification            | Weighted requirements            | Output symbols contain correct weights |

#### **Test Case Group: Resume Scoring**

| TC-ID   | Description                                | Input Data                       | Expected Output   |
|---------|--------------------------------------------|----------------------------------|-------------------|
| TC-02.1 | Full match scoring                         | Resume matching all requirements | Max possible score |
| TC-02.2 | Partial category match                     | Matches only some categories     | Partial score      |
| TC-02.3 | Case-insensitive match                     | "PYTHON" vs "Python"             | Full category score |
| TC-02.4 | Substring match                            | "Python Dev" vs "Python"         | Full category score |
| TC-02.5 | Empty resume fields                        | Resume with empty sections       | 0 score            |

#### **Test Case Group: Ranking Functionality**

| TC-ID   | Description                                | Input Data                       | Expected Output   |
|---------|--------------------------------------------|----------------------------------|-------------------|
| TC-03.1 | Basic ranking order                        | 3 resumes with varying matches   | Correct score-based order |
| TC-03.2 | Tie score handling                         | Resumes with identical scores    | Maintains input order |
| TC-03.3 | Single resume input                        | List with one resume             | Single-item result |
| TC-03.4 | Empty resume list                          | Empty list                       | Returns empty list |

#### **Test Case Group: Edge Cases**

| TC-ID   | Description                                | Input Data                       | Expected Output   |
|---------|--------------------------------------------|----------------------------------|-------------------|
| TC-04.1 | Empty job requirements                     | {}                               | 0 score for all   |
| TC-04.2 | Missing resume sections                    | Resume missing some sections     | Partial scoring   |
| TC-04.3 | Duplicate skills in resume                 | ["Python", "Python"]             | Counts once       |

### **Module: validator.py**

#### **Test Case Group: Parse a well-structured resume and validate presence of all fields**

| TC-ID   | Description                                | Input Data        | Expected Output                                      |
|---------|--------------------------------------------|-------------------|------------------------------------------------------|
| TC-01.1 | Valid resume parses correct structure       | Formatted resume  | All fields extracted correctly (name, education, etc)|
| TC-01.2 | No quote characters around extracted name   | Formatted resume  | `parsed["name"]` does not start/end with quotes      |
| TC-01.3 | Entire summary validates successfully       | Formatted resume  | Validation returns True, HTML is generated           |

#### **Test Case Group: Generate HTML from valid parsed summary and check for correct content**

| TC-ID   | Description                                 | Input Data        | Expected Output                                      |
|---------|---------------------------------------------|-------------------|------------------------------------------------------|
| TC-02.1 | HTML contains expected values for summary   | Formatted resume  | `<li>` and `<strong>` blocks present                 |
| TC-02.2 | HTML structure contains expected tags count | Formatted resume  | Exactly 3 `<ul>` and correct count of `<li>`s        |

#### **Test Case Group: Fail validation when NameSentence is missing**

| TC-ID   | Description                               | Input Data             | Expected Output                        |
|---------|-------------------------------------------|------------------------|----------------------------------------|
| TC-03.1 | Resume without a name triggers error      | Resume without name    | Validation fails, error is not None    |

#### **Test Case Group: Fail validation when ContactSentence is missing**

| TC-ID   | Description                                | Input Data                | Expected Output                      |
|---------|--------------------------------------------|---------------------------|--------------------------------------|
| TC-04.1 | Resume missing contact info fails parsing  | Resume without contact    | Validation fails, error is not None  |
| TC-04.2 | Email with invalid format triggers error   | Email: goku[at]mail.com   | Validation fails, error is not None  |

#### **Test Case Group: Ensure order of education entries is preserved**

| TC-ID   | Description                                | Input Data        | Expected Output                                |
|---------|--------------------------------------------|-------------------|------------------------------------------------|
| TC-05.1 | Master’s should appear before Bachelor’s   | Formatted resume  | First entry is Master’s, second is Bachelor’s  |

#### **Test Case Group: Validate input with alternative but valid formats**

| TC-ID   | Description                                 | Input Data                         | Expected Output         |
|---------|---------------------------------------------|------------------------------------|-------------------------|
| TC-06.1 | Accept phone number with parentheses format | Phone: (234)567-8901               | Validation success      |
| TC-06.2 | Accept LinkedIn with uppercase letters      | LINKEDIN.COM/IN/GOKU               | Validation success      |

#### **Test Case Group: Detect errors when experience information is missing**

| TC-ID   | Description                                 | Input Data             | Expected Output                    |
|---------|---------------------------------------------|------------------------|------------------------------------|
| TC-07.1 | Resume missing experience section fails     | Resume without exp     | Validation fails, error returned  |

#### **Test Case Group: Handle duplicate skills gracefully and validate consistent parsing**

| TC-ID   | Description                                 | Input Data               | Expected Output                    |
|---------|---------------------------------------------|--------------------------|------------------------------------|
| TC-08.1 | Repeated skills are accepted and parsed     | Resume with duplicates   | Validation passes successfully     |
