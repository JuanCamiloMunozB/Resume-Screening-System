from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, HiddenField
from flask_wtf.file import MultipleFileField, FileAllowed
from wtforms.validators import DataRequired

class ResumeUploadForm(FlaskForm):
    skills = StringField(
        "Required Skills (comma-separated)",
    )
    experience = StringField(
        "Required Experience (comma-separated)",
    )
    education = StringField(
        "Required Education (comma-separated)",
    )
    resumes = MultipleFileField(
        "Resumes",
        validators=[
            FileAllowed(['pdf'], 'PDF files only!')
        ],
        render_kw={"multiple": True, "accept": ".pdf"}
    )
    submit = SubmitField("Submit")

    hidden_skills = HiddenField("Skills", id="hidden-skills")
    hidden_experience = HiddenField("Experience", id="hidden-experience")
    hidden_education = HiddenField("Education", id="hidden-education")
    
