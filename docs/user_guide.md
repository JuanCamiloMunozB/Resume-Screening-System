# User Guide

## How to Run the Code

### Prerequisites
- Python installed
- Pip installed
- Visual Studio Code installed (optional)

### Steps

1. Clone the repository and navigate to the project folder:
    ```bash
    git clone https://github.com/Bloque-CED/ti1-2025-1-e10-tulios_programmers.git

    cd ti1-2025-1-e10-tulios_programmers
    ```

2. Set up a virtual environment (optional) in the project folder. Visual Studio Code will automatically detect the virtual environment if you use it:
    ```bash
    python -m venv venv 
    ```

3. Install the required packages (see `requirements.txt`):
    ```bash
    pip install -r requirements.txt
    ```

4. Run the main script:
    ```bash
    python run.py
    ```

    You will see the following output. Follow the link to access the web application:
    ```bash
     * Serving Flask app 'app'
     * Debug mode: on
    WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
     * Running on http://127.0.0.1:5000
    Press CTRL+C to quit
     * Restarting with stat
     * Debugger is active!
     * Debugger PIN: 444-919-526
    ```

## How to Use the Web Application

When you access the web application, you will see a form with the following fields:
![alt text](images/image0.png)

The first three fields allow multiple values so the program can generate a list. To create the list, enter a value and press Enter; this will create a new item, represented as a tag, in the list:
![alt text](images/image.png)

You can remove a tag by clicking on the "x" icon next to it. For the first three fields, you can enter the following values:

- **Skills**: The skills you are looking for in candidates. For example, "Python", "Java", "C++".
- **Experience**: The position you want the candidate to have experience in. For example, "Senior Software Engineer", "Software Engineer" (it is not necessary to specify the level of the position).
- **Education**: The education you are looking for in candidates. For example, "B.Sc. in Computer Science", "M.Sc. in Computer Science", "Ph.D. in Computer Science" (it is necessary to specify the level of education as shown in the example).

![alt text](images/image-1.png)

Next, you can add multiple PDF files to the program by clicking on the box that says "Drag and drop files here or click to upload." This will open a file explorer where you can select the files you want to upload. You can also drag and drop files into the box. The program will only accept PDF files, so if you try to upload a different type of file, it will show an error message after you submit the form. Once you have selected the files, they will be displayed below the box. You can remove a file by clicking on the "x" icon next to it.

> **Important Note**: You can use the sample resumes available in the `data/test_resumes/` folder to test the program's functionality.

To submit the form, click on the "Submit" button. The program will process the files and display the results on a new page:

![alt text](images/image-2.png)

The results will show the following information:
- **Job Requirements**: The input job requirements, which are the values you entered in the first three fields of the form.
  ![alt text](images/image-3.png)
- **Processed Resumes Ranking**: The resumes that were processed by the program, ranked according to their relevance to the job requirements.
  ![alt text](images/image-4.png)
  If the PDF files were not valid, the program will show a message that says "No resumes were processed." This means the program was not able to extract any text from the PDF files.
  ![alt text](images/image-5.png)
- **Invalid Resumes**: The resumes that were not processed by the program, either because they were empty or didn't meet the screener criteria (see [Modules Design](modules_design.md) for more details).
  ![alt text](images/image-6.png)

If you want to go back to the form, click on the "Upload More Files" button. This will take you back to the main page, where you can enter new job requirements and upload new PDF files.
![alt text](images/image-7.png)