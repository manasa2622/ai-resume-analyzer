from flask import Flask, request
from ai.resume_parser import extract_text_from_pdf
from ai.text_cleaner import clean_text
from ai.skills import extract_skills
from ai.matcher import match_resume_job
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "Resume Analyzer App is Running 🚀"

@app.route("/upload", methods=["POST"])
def upload_resume():
    # get inputs
    file = request.files.get("resume")
    job_description = request.form.get("job_desc")

    if not file:
        return "No resume uploaded"

    if not job_description:
        job_description = ""

    # save resume
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    # process resume
    text = extract_text_from_pdf(file_path)
    cleaned_text = clean_text(text)
    skills = extract_skills(cleaned_text)

    # calculate match percentage
    match_percent = match_resume_job(cleaned_text, job_description)

    # result page (styled)
    return f"""
    <html>
    <head>
        <title>Resume Analysis Result</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f6f9ff;
            }}
            .container {{
                max-width: 800px;
                margin: 40px auto;
                background: white;
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.1);
            }}
            h2 {{
                text-align: center;
                color: #2c3e50;
            }}
            .bar {{
                background: #e0e0e0;
                border-radius: 20px;
                overflow: hidden;
                margin: 15px 0;
            }}
            .bar-fill {{
                width: {match_percent}%;
                background: #4f46e5;
                color: white;
                padding: 10px;
                text-align: center;
                font-weight: bold;
            }}
            .section {{
                margin-top: 25px;
            }}
        </style>
    </head>

    <body>
        <div class="container">
            <h2>Resume Analysis Result</h2>

            <div class="section">
                <h3>Match Percentage</h3>
                <div class="bar">
                    <div class="bar-fill">{match_percent}%</div>
                </div>
            </div>

            <div class="section">
                <h3>Extracted Skills</h3>
                <p>{', '.join(skills)}</p>
            </div>

            <div class="section">
                <h3>Resume Preview</h3>
                <p>{cleaned_text[:600]}</p>
            </div>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
