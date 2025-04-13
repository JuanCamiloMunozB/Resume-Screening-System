# Valid Resumes Format

This section outlines the valid resume domain for the application processing system. It describes the expected structure, content, and format of resumes that the system can handle. The goal is to ensure that resumes are well-formed and contain all necessary information for effective screening.
The system is designed to process resumes only in PDFs. The resumes should contain the following sections, which are essential for the screening process:

## Estructure of Resumes
A valid resume should be structured with clearly defined sections. The expected sections include:

### 1. Name
- Should appear as the first non-empty line.
- Should not contain email addresses, phone numbers, or section headers like "SUMMARY", "EDUCATION", etc.

### 2. Contact Information
- Must be labeled explicitly as **CONTACT INFORMATION**.
- Can contain:
  - Email: A valid email address (e.g., `example@email.com`).
  - Phone Number: A phone number that may include country codes (e.g., `+1 123-456-7890`).
  - LinkedIn Profile: A LinkedIn URL (e.g., `https://www.linkedin.com/in/username`).

### 3. Summary
- Must be labeled explicitly as **SUMMARY**.
- Should be a block of text summarizing the candidate’s profile.
- Line breaks will be removed to create a single coherent paragraph.
- To ensure consistent and meaningful summaries, the system validates the **SUMMARY** section using a context-free grammar (CFG), as defined below:

#### 3.1 Name Sentence
- **Format:**  
  `FullName is a Descriptor.`  
- **Example:**  
  `John Doe is a skilled software engineer.`  
- **Requirements:**
  - The name (FullName) must start with a capital letter and consist of two or more words.
  - The sentence must include the string "is a" followed by a description (Descriptor) that ends with a period.

#### 3.2 Education Sentence
- **Fixed Format:**  
  The sentence must start with the prefix: `"Holding"`
- **Internal Structure:**  
  A list (comma-separated) of education items must follow. Each item should be in the format:
  ```
  <Degree> in <Field> from <Institution>
  ```
- **Example:**  
`Holding Master of Science in Artificial Intelligence from Stanford University, Bachelor of Science in Computer Science from Tokyo University.`

#### 3.3 Experience Sentence
- **Fixed Format:**  
  The sentence must begin with a pronoun ("He" or "She") and follow this pattern:  
  `He is a <level> engineer that has accumulated <years> years of experience at <list of companies>.`
- **Internal Structure:**  
  The list of companies should be comma-separated.
- **Example:**  
`He is a senior engineer that has accumulated 5 years of experience at ABC Corp, DEF Tech, GHI Innovations.`

#### 3.4 Skills Sentence
- **Fixed Format:**  
  The sentence must begin with a possessive pronoun ("His" or "Her") followed by: `"strengths lie in"`
- **Internal Structure:**  
  A list of skills, separated by commas, should be provided.
- **Example:**  
`His strengths lie in Python programming, machine learning, web development with Flask.`

#### 3.5 Contact Sentence
- **Fixed Format:**  
  The sentence must follow one of the following forms:
  - `He can be reached at <Email>, <Phone>, or via LinkedIn at <LinkedIn>.`
  - `Contact information: <Email>, <Phone>, LinkedIn: <LinkedIn>.`
- **Example:**  
  `He can be reached at johndoe@example.com, 123-456-7890, or via LinkedIn at linkedin.com/in/johndoe.`

### 4. Education
- Must be labeled explicitly as **EDUCATION**.
- Must contain degree details in the format:
  - `B.Sc. in [Field], [Institution]`
  - `M.Sc. in [Field], [Institution]`
  - `Ph.D. in [Field], [Institution]`
  - Example: `M.Sc. in Computer Science, MIT`

### 5. Experience
- Must be labeled explicitly as **EXPERIENCE**.
- Each job should be listed in the format:
  - `[Job Title], [Company], [Start Year-End Year or Present]`
  - Example: `Software Engineer, Google, 2018-Present`
- Multiple job entries can be listed under this section.

### 6. Skills
- Must be labeled explicitly as **SKILLS**.
- Skills should be separated by commas or line breaks.
- Example:
  - `Python, Machine Learning, Data Analysis`
  - Or:
    ```
    Python
    Machine Learning
    Data Analysis
    ```

## Formatting Guidelines
- Section headers must be in uppercase: **SUMMARY, EDUCATION, EXPERIENCE, SKILLS, CONTACT INFORMATION**.
- A colon (`:`) after section headers is optional.
- Content within each section should be formatted as described above.
- Information should be structured under the correct section for successful extraction.

## Justification for the Structure
The structure is designed to ensure that resumes can be accurately parsed and processed by the system. The following considerations justify this format:

- **Clear Section Headers:** The system relies on well-defined headers to locate relevant information efficiently.
- **Consistent Formatting:** Regular expressions used in the parsing process depend on predictable structures to extract data correctly.
- **Separation of Concerns:** By dividing resumes into sections, the system can effectively categorize and rank information such as education, experience, and skills.
- **Improved Accuracy:** Ensuring that job titles, dates, and degrees are formatted consistently helps prevent misclassification or missed information.

## Example of a Valid Resume

[Here](../data/test_resumes/valid-summary-resume.pdf) is an example of a valid resume that adheres to the specified structure and formatting guidelines. It contains all the required sections, and the information is presented in a clear and structured manner, ensuring compliance with the outlined standards. The following is another example of a valid resume that adheres to the specified structure and formatting guidelines:
```plaintext
John Doe

CONTACT INFORMATION:
johndoe@email.com
+1 123-456-7890
https://www.linkedin.com/in/johndoe

SUMMARY:
John Doe is a skilled software engineer.
Holding Master of Science in Artificial Intelligence from Stanford University, Bachelor of Science in Computer Science from Tokyo University.
He is a senior engineer that has accumulated 5 years of experience at Google, Microsoft, Amazon.
His strengths lie in Python programming, machine learning, web development with Flask.
He can be reached at johndoe@example.com, 123-456-7890, or via LinkedIn at linkedin.com/in/johndoe.

EDUCATION:
B.Sc. in Computer Science, Stanford University
M.Sc. in Artificial Intelligence, MIT

EXPERIENCE:
Software Engineer, Google, 2018-Present
Data Scientist, Facebook, 2015-2018

SKILLS:
Python, Machine Learning, Deep Learning, Data Analysis
```

If a resume does not conform to these guidelines, it may lead to incomplete or incorrect data extraction, which can affect the overall performance of the resume screening system. The system will attempt to process resumes that do not strictly follow these guidelines, but the results may be less reliable.

# Module Design: Functions, Inputs, and Outputs

This section outlines the design of the main functions in each module of the resume screening system. It describes the inputs, outputs, and purposes of each function. For better understanding, consider the following modules:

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
  "data/uploads/resume2.pdf", 
  "data/uploads/resume3.pdf",
  "data/uploads/resume4.pdf",
]
```

### Outputs:

#### List of Ranked Resumes and Invalid Resumes:
```python
(
  [
    {
      "name": "John Doe",
      "filename": "resume1.pdf",
      ...
      "classification": "Highly Qualified",
      "score": 10
    },
    {
      "name": "Jane Smith",
      "filename": "resume2.pdf",
      ...
      "classification": "Needs Review",
      "score": 8
    },
    {
      "name": "Alice Johnson",
      "filename": "resume3.pdf",
      ...
      "classification": "Rejected",
      "score": 5
    }
    ...
  ],
  [
    {
      "filename": "resume4.pdf",
      ...
    },
    {
      "filename": "resume5.pdf",
      ...
    }
  ]
)
```
**NOTE:** the list of ranked resumes is sorted in descending order according to scores.

### Functions:

#### Main Function:

`screen_resumes(job_requirements: dict, resume_paths: list) -> tuple`
- **Input**: Job requirements dictionary, list of resume file paths
- **Output**: Tuple containing two lists: ranked resumes and invalid resumes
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
CONTACT INFORMATION:
john.doe@example.com
+1-234-567-8901
SUMMARY: 
Experienced developer with a focus on Python.
EDUCATION:
B.Sc. in Computer Science, XYZ University
EXPERIENCE:
Software Engineer, ABC Corp, 2019-2024
SKILLS:
Python, Machine Learning, Flask
```

**NOTE:** The raw resume text can be extracted from a PDF, Word document, or other formats. It may contain unstructured data with varying formats that would differ from the example above. Example of resumes that the system can handle are in the `data/test_resumes` folder.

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
  "experience": ["Software Engineer, ABC Corp, 2019-2024"],
  "skills": ["Python", "Machine Learning", "Flask"]
  "summary": "Experienced developer with a focus on Python."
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
- **Output**: Dictionary with identified sections (contact information,education, experience, skills and summary)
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

`extract_summary(text_section: str) -> str`
- **Input**: Summary section text (string)
- **Output**: Extracted summary text (string)
- **Purpose**: Extracts the summary from the resume text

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
  "experience": ["Software Engineer, ABC Corp, 2019-2024"],
  "skills": ["Python", "Machine Learning", "Flask"]
  "summary": "Experienced developer with a focus on Python."
}
```

### Outputs:

#### Classification:

``` python
{
  "name": "John Doe",
  "contact_info": {
    "email": "john.doe@example.com",
    "phone": "+1-234-567-8901",
    "linkedin": "",
  },
  "education": ["B.Sc. in Computer Science, XYZ University"],
  "experience": ["Software Engineer, ABC Corp, 2019-2024"],
  "skills": ["Python", "Machine Learning", "Flask"]
  "summary": "Experienced developer with a focus on Python."
  "classification": "Highly Qualified", # New key added
}
```

### Functions:

#### Main Function:

`classify_resume(resume_data: dict, job_requirements: dict) -> dict`
- **Input**: Resume data dictionary
- **Output**: Classification string added to the resume data dictionary (e.g., "Highly Qualified", "Needs Review", "Rejected")
- **Purpose**: Runs the resume through the DFA to determine classification

#### Helper Functions:

`build_dfa() -> DeterministicFiniteAutomaton`
- **Output**: DFA object (from pyformlang)
- **Purpose**: Creates a deterministic finite automaton for classifying resumes

`check_category(category: str, resume_data: dict, job_requirements: dict) -> bool`
- **Input**: Category string (e.g., "skills", "experience", "education"), resume data dictionary, job requirements dictionary
- **Output**: Boolean indicating if the resume meets the category requirements
- **Purpose**: Checks if the resume data meets the job requirements for a specific category. 

`transition_exists(dfa: DeterministicFiniteAutomaton, state: State, category: Symbol) -> bool`
- **Input**: DFA object, current state, category symbol
- **Output**: Boolean indicating if a transition exists in the DFA for the given state and category
- **Purpose**: Checks if a transition exists in the DFA for the given state and category symbol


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
    "contact_info": {
      "email": "john.doe@example.com",
      "phone": "+1-234-567-8901",
      "linkedin": "",
    },
    "education": ["B.Sc. in Computer Science, XYZ University"],
    "experience": ["Software Engineer, ABC Corp, 2019-2024"],
    "skills": ["Python", "Machine Learning", "Flask"]
    "summary": "Experienced developer with a focus on Python."
    "classification": "Highly Qualified",
  },
  {
    "name": "Jane Smith",
    "contact_info": {
      "email": "jane.smith@example.com",
      "phone": "+1-234-567-8901",
      "linkedin": "",
    },
    "education": ["B.Sc. in Computer Science, XYZ University"],
    "experience": ["Software Engineer, ABC Corp, 2019-2024"],
    "skills": ["Python"]
    "summary": "Experienced developer with a focus on Python."
    "classification": "Needs Review",
  }
  ...
]
```

### Outputs:

#### Ranked Resumes:

```python
[
  {
    "name": "John Doe",
    "contact_info": {...}
    ...
    "score": 10 # Example score
  },
  {
    "name": "Jane Smith",
    "contact_info": {...}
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

`build_fst(job_requirements: dict) -> FST`
- **Input**: Dictionary of job requirements
- **Output**: FST object (using pyformlang)
- **Purpose**: Creates a finite state transducer for scoring resumes

`score_resume(resume_data: dict, fst: FST) -> int`
- **Input**: Resume data dictionary, FST object
- **Output**: Numerical score
- **Purpose**: Calculates overall score by running resume through the FST

## 5. Validator Module (`validator.py`)

The Validator Module is responsible for checking the well-formedness and completeness of the resume summary section. It uses a context‐free grammar (CFG) defined with textx to ensure that each summary adheres to the required syntax and structure before being used for visualization. This validation step increases the overall reliability of the resume screening system by preventing downstream errors caused by malformed summaries.

### Inputs

#### Resume Data
```python
  {
    "name": "John Doe",
    "contact_info": {
      "email": "john.doe@example.com",
      "phone": "+1-234-567-8901",
      "linkedin": "",
    },
    "education": ["B.Sc. in Computer Science, XYZ University"],
    "experience": ["Software Engineer, ABC Corp, 2019-2024"],
    "skills": ["Python", "Machine Learning", "Flask"]
    "summary": "Experienced developer with a focus on Python."
  }
```

### Outputs

- **Validation Result**:  
  A tuple containing:  
  - A boolean value indicating whether the summary complies with the CFG.
  - An html formatted string for visualizing the resume summary.
  - An error message detailing any validation issues if the summary is malformed. (only if the summary is invalid)
  
  ```python
  (True, 
  """
  <h1>John Doe</h1> 
  <p>Experienced developer with a focus on Python.</p>
  """,
  None)
  ```
  Note that the HTML string is a simplified example and can be more complex depending on the summary content.

### Functions

#### Main Function

`validate_summary(resume_data: dict) -> Tuple[bool, Optional[str], Optional[str]]`
- **Input**: A dictionary containing resume data.
- **Output**: A tuple containing:
  - A boolean indicating whether the summary is valid.
  - An HTML formatted string for visualizing the resume summary.
  - An error message detailing any validation issues if the summary is malformed. (only if the summary is invalid)
- **Purpose**: Validates the resume data against the predefined CFG using textx. Ensures that the summary is syntactically correct and complete.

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
  - **Output**: A formatted HTML string for visualizing the resume summary.
  - **Purpose**: Converts the structured summary into a human-readable format for recruiters.

# Basic Workflow of the System

## Overview
The resume screening system follows a structured pipeline to process, classify, rank, and validate resumes based on job requirements. Below is the step-by-step workflow. To see the workflow in action, you can check the [`resume_screener.py`](../app/models/resume_screener.py) file, which contains the main function that orchestrates the entire process.

## Workflow Steps

1. **Extract Text from Resume Files**
   - The system reads the raw text from provided resume files (PDFs).

2. **Preprocessing**
   - Extracts structured data from the raw resume text.
   - Parses sections such as contact information, skills, education, and experience.

3. **Validation**
   - Uses a context-free grammar (CFG) to validate the summary section of the resume.
   - If invalid, the resume is stored in a separate list with the validation error.

4. **Classification**
   - Uses a deterministic finite automaton (DFA) to classify resumes based on job requirements.
   - Assigns a classification label to each resume.

5. **Enhancement**
   - Stores the filename and an HTML visualization of the resume for recruiter review.

6. **Ranking**
   - Uses a finite state transducer (FST) to rank resumes based on their suitability for the job.
   
7. **Return Results**
   - Returns two lists:
     - A list of ranked resumes.
     - A list of invalid resumes with errors.
