from flask import Blueprint, request, render_template, redirect, url_for
from PyPDF2 import PdfReader
from app.models import preprocessor, classifier, ranker, validator

main = Blueprint('main', __name__)

@main.route('/')
def home():
    error = request.args.get('error')
    return render_template('index.html', error=error)

@main.route('/upload', methods=['POST'])
def upload():
    files = request.files.getlist('resumes')
    results = []

    for file in files:
        # Read the PDF and ensure it has exactly 1 page
        try:
            pdf_reader = PdfReader(file)
            if len(pdf_reader.pages) != 1:
                return redirect(url_for('main.home', error=f"File '{file.filename}' has more than one page. Please upload single-page resumes."))


            # Extract text from the single page
            text = pdf_reader.pages[0].extract_text() or ""

        except Exception as e:
            return redirect(url_for('main.home', error=f"Error reading '{file.filename}': {str(e)}"))

        
        # Process the resume using your modules (dummy calls shown)
        # processed_text = preprocessor.process_text(text)
        # classification = classifier.classify(processed_text)
        # ranking = ranker.rank(classification)
        # valid_summary = grammar_validator.validate_summary(processed_text)

        # Store each file's result
        results.append({
            'filename': file.filename,
        })

    # Render a results page with the list of results
    return render_template('results.html', results=results)
