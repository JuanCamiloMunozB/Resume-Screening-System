# Module Design: Functions, Inputs, and Outputs

This document outlines the design of the main functions in each module of the resume screening system. It describes the inputs, outputs, and purposes of each function. For better understanding, consider the following modules:

## 1. Resume Screener (`resume_screener.py`)
The Resume Screener module is the main module of the system. It contains functions that preprocess resumes, classify them based on job requirements, rank them based on relevance, and validate resume summaries. This module orchestrates the entire resume screening process by integrating and calling functions from the preprocessor, classifier, ranker, and validator modules.

### Inputs:

#### Job Requirements:
```python
{
  "skills": ["Python", "Machine Learning", "Flask"],
  "experience": ["Software Engineer"],
  "education": ["B.Sc. in Computer Science"]
}
```

#### List of Resumes File Paths:
```python
[
  "data/uploads/resume1.pdf", 
  "data/uploads/resume2.docx", 
  "data/uploads/resume3.txt"
]
```

### Outputs:

#### List of Resumes with Classification and Ranking:
```python
[
  {
    "name": "John Doe",
    ...
    "classification": "Highly Qualified",
    "score": 10
  },
  {
    "name": "Jane Smith",
    ...
    "classification": "Needs Review",
    "score": 8
  },
  {
    "name": "Alice Johnson",
    ...
    "classification": "Rejected",
    "score": 5
  }
  ...
]
```
**NOTE:** the list is sorted in descending order according to scores.

### Functions:

#### Main Function:

`screen_resumes(job_requirements: dict, resume_paths: list) -> list`
- **Input**: Job requirements dictionary, list of resume file paths
- **Output**: List of resume dictionaries with classification and ranking
- **Purpose**: Main function that screens resumes based on job requirements by calling other modules

#### Helper Functions:

`extract_text_from_pdf(pdf_path: str) -> str`
- **Input**: Path to a PDF file
- **Output**: Extracted text from the PDF
- **Purpose**: Extracts text content from a PDF file

## 2. Preprocessor Module (`preprocessor.py`)

The preprocessor module contains functions that extract structured information from raw resume text by using regex. It identifies sections like education, experience, skills, and contact information. The extracted data is then standardized and returned for further processing:

### Inputs 

#### Raw Resume Text:
```
John Doe
john.doe@example.com
+1-234-567-8901
B.Sc. in Computer Science, XYZ University
Software Engineer, ABC Corp, 2019-2024
Skills: Python, Machine Learning, Flask
```

**NOTE:** The raw resume text can be extracted from a PDF, Word document, or other formats. It may contain unstructured data with varying formats that would differ from the example above.

### Output 

#### Standardized Resume Data Format:

```python
{
  "name": "John Doe",
  "contact_info": {
    "email": "john.doe@example.com",
    "phone": "+1-234-567-8901",
    "linkedin": "",
  },
  "education": ["B.Sc. in Computer Science, XYZ University"],
  "experience": ["Software Engineer at ABC Corp, 2019-2024"],
  "skills": ["Python", "Machine Learning", "Flask"]
}
```

### Functions:

#### Main Function:

`preprocess_resume(resume_text: str) -> dict`
- **Input**: Path to resume file
- **Output**: Structured dictionary with all extracted information
- **Purpose**: Main function that orchestrates the extraction process

#### Helper Functions:

`extract_sections(resume_text: str) -> dict`
- **Input**: Raw resume text (string)
- **Output**: Dictionary with identified sections (education, experience, skills, etc.)
- **Purpose**: Splits resume into logical sections using regex pattern matching

`extract_name(resume_text: str) -> str`
- **Input**: Raw resume text (string)
- **Output**: Extracted name  
- **Purpose**: Extracts the name from the resume text

`extract_contact_info(resume_text: str) -> dict`
- **Input**: Raw resume text (string)
- **Output**: Dictionary with contact details (name, email, phone, linkedin, etc.)
- **Purpose**: Extracts personal/contact information using regex patterns

`extract_skills(text_section: str) -> list`
- **Input**: Skills section text (string)
- **Output**: List of identified skills
- **Purpose**: Identifies technical and soft skills from text

`extract_education(text_section: str) -> list`
- **Input**: Education section text (string)
- **Output**: List of dictionaries with education details (institution, degree, dates)
- **Purpose**: Parses education information with regex

`extract_experience(text_section: str) -> list`
- **Input**: Experience section text (string)
- **Output**: List of dictionaries with job details (company, title, duration, responsibilities)
- **Purpose**: Parses work experience information with regex

## 3. Classifier Module (`classifier.py`)

The classifier module contains functions that classify resumes based on job requirements. It uses a deterministic finite automaton (DFA) to model the job requirements and check if a resume meets those requirements. The classification can be "Highly Qualified," "Needs Review," or "Rejected."

### Inputs:

#### Job Requirements:
```python
{
  "skills": ["Python", "Machine Learning", "Flask"],
  "experience": ["Software Engineer"],
  "education": ["B.Sc. in Computer Science"]
}
```

#### Resume Data:
```python
{
  "name": "John Doe",
  "contact_info": {
    "email": "john.doe@example.com",
    "phone": "+1-234-567-8901",
    "linkedin": "",
  },
  "education": ["B.Sc. in Computer Science, XYZ University"],
  "experience": ["Software Engineer at ABC Corp, 2019-2024"],
  "skills": ["Python", "Machine Learning", "Flask"]
}
```

### Outputs:

#### Classification:

``` python
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "+1-234-567-8901",
  "education": ["B.Sc. in Computer Science, XYZ University"],
  "experience": ["Software Engineer at ABC Corp (2019-2024)"],
  "skills": ["Python", "Machine Learning", "Flask"],
  "classification": "Highly Qualified", # New key added
}
```

### Functions:

#### Main Function:

`classify_resume(resume_data: dict, job_requirements: dict) -> dict`
- **Input**: Resume data dictionary
- **Output**: Classification string (e.g., "Highly Qualified", "Needs Review", "Rejected")
- **Purpose**: Runs the resume through the DFA to determine classification

#### Helper Functions:

`build_dfa(job_requirements: dict) -> object`
- **Input**: Dictionary of job requirements
- **Output**: DFA object (from pyformlang)
- **Purpose**: Creates a deterministic finite automaton based on job requirements

`check_requirements(resume_data: dict, job_requirements: dict) -> bool`
- **Input**: Resume data dictionary, job requirements dictionary
- **Output**: Boolean indicating if requirement is met
- **Purpose**: Checks if a specific requirement is satisfied in the resume

## 4. Ranker Module (`ranker.py`)

The Ranker module contains functions that rank resumes based on the completeness and relevance of the information provided. It utilizes a Finite State Transducer (FST) to assign scores to resumes by evaluating how well the skills and qualifications align with the job requirements. The scoring system is defined by the job requirements, and resumes are ranked in descending order of their scores.

### Inputs:

#### Job Requirements:
```python
{
  "skills": ["Python", "Machine Learning", "Flask"],
  "experience": ["Software Engineer"],
  "education": ["B.Sc. in Computer Science"]
}
```

#### List of resumes

```python
[
  {
    "name": "John Doe",
    "contact_info": {...}
    ...
  },
  {
    "name": "Jane Smith",
    "contact_info": {...}
    ...
  },
  ...
]
```

### Outputs:

#### Ranked Resumes:

```python
[
  {
    "name": "John Doe",
    "email": "john.doe@example.com",
    ...
    "score": 10 # Example score
  },
  {
    "name": "Jane Smith",
    "email": "jane.smith@example.com"
    ...
    "score": 8 # Example score
  },
  ...
]
```

### Functions:

#### Main Function:

`rank_resumes(resumes: list, job_requirements: dict) -> list`
- **Input**: List of resume data dictionaries, job requirements dictionary
- **Output**: List of ranked resume dictionaries with scores
- **Purpose**: Main function that ranks multiple resumes by their scores

#### Helper Functions:

`build_fst(job_requirements: dict) -> object`
- **Input**: Dictionary of job requirements
- **Output**: FST object (using pyformlang)
- **Purpose**: Creates a finite state transducer for scoring resumes

`score_resume(resume_data: dict, fst: object) -> float`
- **Input**: Resume data dictionary, FST object
- **Output**: Numerical score
- **Purpose**: Calculates overall score by running resume through the FST

## 5. Validator Module (`validator.py`)

The Validator Module is responsible for checking the well-formedness and completeness of the resume summary section. It uses a context‐free grammar (CFG) defined with textx to ensure that each summary adheres to the required syntax and structure before being used for visualization. This validation step increases the overall reliability of the resume screening system by preventing downstream errors caused by malformed summaries.

### Inputs

- **Summary Text**: The raw summary content extracted or generated from the resume.  
  _Example:_
```python
  {
    "name": "John Doe",
      "contact_info": {
        "email": "john.doe@example.com",
        "phone": "+1-234-567-8901",
        "linkedin": "",
      },
      "education": ["B.Sc. in Computer Science, XYZ University"],
      "experience": ["Software Engineer at ABC Corp, 2019-2024"],
      "skills": ["Python", "Machine Learning", "Flask"]
      "summary": "Software engineer with 5+ years of experience specializing in backend development, cloud computing, and microservices architecture."
  }
```

- **Grammar Definition**: A context-free grammar (CFG) specification (typically stored in an external file) that defines the correct structure for the summary section.

### Outputs

- **Validation Result**:  
  A tuple containing:  
  - A boolean value indicating whether the summary complies with the CFG.
  - A parsed summary as a structured dictionary if the validation succeeds (or `None` otherwise).
  - An error message detailing any validation issues if the summary is malformed.
  
  _Example:_
  ```python
  (True, { ...parsed summary... }, None)
  ```

### Functions

#### Main Function

`validate_summary(summary_text: str) -> Tuple[bool, Optional[dict], Optional[str]]`
- **Input**: The raw summary text (string).
- **Output**: A tuple with a boolean validation result, the parsed summary (if valid), and an error message (if invalid).
- **Purpose**: Validates the summary text against the predefined CFG using textx. Ensures that the summary is syntactically correct and complete.

#### Helper Functions

- `load_grammar(grammar_file: str) -> object`  
  - **Input**: Path to the CFG definition file.
  - **Output**: A grammar object loaded by textx.
  - **Purpose**: Loads and prepares the CFG to be used for validating summary texts.

- `parse_summary(summary_text: str, grammar: object) -> dict`
  - **Input**: A summary text string and the grammar object.
  - **Output**: A parsed summary in structured (e.g., JSON/dictionary) form.
  - **Purpose**: Parses the summary according to the CFG rules and returns a structured representation if it is valid.

- `generate_visualization(parsed_summary: dict) -> str`
  - **Input**: The validated and parsed summary dictionary.
  - **Output**: A formatted HTML or markdown string for visualizing the resume summary.
  - **Purpose**: Converts the structured summary into a human-readable format for recruiters.
