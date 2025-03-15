from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from flask_wtf.file import MultipleFileField, FileAllowed, FileRequired
from wtforms.validators import DataRequired

class ResumeUploadForm(FlaskForm):
    skills = StringField(
        "Required Skills (comma-separated)",
        validators=[DataRequired()],
    )
    experience = StringField(
        "Required Experience (comma-separated)",
        validators=[DataRequired()],
    )
    education = StringField(
        "Required Education (comma-separated)",
        validators=[DataRequired()],
    )
    resumes = MultipleFileField(
        "Resumes",
        validators=[
            FileAllowed(['pdf'], 'PDF files only!')
        ],
        render_kw={"multiple": True, "accept": ".pdf"}
    )
    submit = SubmitField("Submit")
