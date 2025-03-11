# Module Design: Functions, Inputs, and Outputs

## 1. Preprocessor Module (`preprocessor.py`)

### Functions:

#### `extract_sections(resume_text: str) -> dict`
- **Input**: Raw resume text (string)
- **Output**: Dictionary with identified sections (education, experience, skills, etc.)
- **Purpose**: Splits resume into logical sections using regex pattern matching

#### `extract_contact_info(resume_text: str) -> dict`
- **Input**: Raw resume text (string)
- **Output**: Dictionary with contact details (name, email, phone, linkedin, etc.)
- **Purpose**: Extracts personal/contact information using regex patterns

#### `extract_skills(text_section: str) -> list`
- **Input**: Skills section text (string)
- **Output**: List of identified skills
- **Purpose**: Identifies technical and soft skills from text

#### `extract_education(text_section: str) -> list`
- **Input**: Education section text (string)
- **Output**: List of dictionaries with education details (institution, degree, dates)
- **Purpose**: Parses education information with regex

#### `extract_experience(text_section: str) -> list`
- **Input**: Experience section text (string)
- **Output**: List of dictionaries with job details (company, title, duration, responsibilities)
- **Purpose**: Parses work experience information with regex

#### `preprocess_resume(file_path: str) -> dict`
- **Input**: Path to resume file
- **Output**: Structured dictionary with all extracted information
- **Purpose**: Main function that orchestrates the extraction process

## 2. Classifier Module (`classifier.py`)

### Functions:

#### `build_dfa(job_requirements: dict) -> object`
- **Input**: Dictionary of job requirements
- **Output**: DFA object (from pyformlang)
- **Purpose**: Creates a deterministic finite automaton based on job requirements

#### `define_states(job_requirements: dict) -> tuple`
- **Input**: Dictionary of job requirements
- **Output**: Tuple of (states, alphabet, transitions, initial_state, final_states)
- **Purpose**: Defines the components of the DFA

#### `check_requirement(resume_data: dict, requirement: str) -> bool`
- **Input**: Resume data dictionary, specific requirement string
- **Output**: Boolean indicating if requirement is met
- **Purpose**: Checks if a specific requirement is satisfied in the resume

#### `classify_resume(resume_data: dict, dfa: object) -> str`
- **Input**: Resume data dictionary, DFA object
- **Output**: Classification string (e.g., "Highly Qualified", "Needs Review", "Rejected")
- **Purpose**: Runs the resume through the DFA to determine classification

#### `get_classification_explanation(resume_data: dict, dfa: object) -> dict`
- **Input**: Resume data dictionary, DFA object
- **Output**: Dictionary with classification and explanation
- **Purpose**: Provides reasoning for why a resume received its classification

## 3. Ranker Module (`ranker.py`)

### Functions:

#### `build_fst(job_requirements: dict) -> object`
- **Input**: Dictionary of job requirements
- **Output**: FST object (using pyformlang)
- **Purpose**: Creates a finite state transducer for scoring resumes

#### `define_scoring_rules(job_requirements: dict) -> dict`
- **Input**: Dictionary of job requirements
- **Output**: Dictionary mapping skills/qualifications to scores
- **Purpose**: Defines how different qualifications are weighted

#### `transform_skill(skill: str, job_context: dict) -> tuple`
- **Input**: Skill string, job context dictionary
- **Output**: Tuple of (normalized_skill, weight)
- **Purpose**: Normalizes and weights skills based on job relevance

#### `score_resume(resume_data: dict, fst: object) -> float`
- **Input**: Resume data dictionary, FST object
- **Output**: Numerical score
- **Purpose**: Calculates overall score by running resume through the FST

#### `rank_resumes(resumes: list, job_requirements: dict) -> list`
- **Input**: List of resume data dictionaries, job requirements dictionary
- **Output**: List of ranked resume dictionaries with scores
- **Purpose**: Main function that ranks multiple resumes by their scores

## 4. Validator Module (`validator.py`)

### Functions:

#### `define_grammar() -> str`
- **Input**: None
- **Output**: textx grammar definition string
- **Purpose**: Defines the context-free grammar for resume summaries

#### `create_metamodel() -> object`
- **Input**: None
- **Output**: textx metamodel
- **Purpose**: Creates a metamodel from the grammar definition

#### `validate_summary(summary_text: str, metamodel: object) -> tuple`
- **Input**: Summary text, textx metamodel
- **Output**: Tuple of (is_valid, error_message)
- **Purpose**: Validates a summary against the grammar

#### `parse_summary(summary_text: str, metamodel: object) -> object`
- **Input**: Summary text, textx metamodel
- **Output**: Parsed summary object
- **Purpose**: Parses a valid summary into a structured object

#### `generate_html(summary_object: object) -> str`
- **Input**: Parsed summary object
- **Output**: HTML string representation
- **Purpose**: Generates HTML visualization of the summary

#### `generate_markdown(summary_object: object) -> str`
- **Input**: Parsed summary object
- **Output**: Markdown string representation
- **Purpose**: Generates Markdown visualization of the summary

