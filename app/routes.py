import os
import json
from flask import Blueprint, request, render_template, redirect, url_for
from werkzeug.utils import secure_filename
from app.models import resume_screener
from app.forms.form import ResumeUploadForm

main = Blueprint('main', __name__)
UPLOAD_FOLDER = 'data/uploads'

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@main.route('/', methods=['GET'])
def home():
    form = ResumeUploadForm()
    error = request.args.get('error')

    return render_template('index.html', error=error, form=form)

@main.route('/upload', methods=['POST'])
def upload():
    form = ResumeUploadForm()
    if form.validate_on_submit():
        files_paths = []
        for file in form.resumes.data:
            file_path = os.path.join(UPLOAD_FOLDER, secure_filename(file.filename))
            file.save(file_path)
            files_paths.append(file_path)
            
        job_requirements = {
            "skills": json.loads(request.form.get("hidden_skills", "[]")),
            "experience": json.loads(request.form.get("hidden_experience", "[]")),
            "education": json.loads(request.form.get("hidden_education", "[]"))
        }
        
        screened_results, invalid_resumes = resume_screener.screen_resumes(job_requirements, files_paths)
        
        for path in files_paths:
            os.remove(path)

        return render_template('results.html', results=screened_results, invalid_resumes=invalid_resumes, job_requirements=job_requirements)
    else:
        return redirect(url_for('main.home', error="Form validation failed. Please check your inputs."))
