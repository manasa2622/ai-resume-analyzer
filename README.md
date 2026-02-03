# AI Resume Analyzer

An AI-powered web application that analyzes resumes and compares them with job descriptions to calculate a match percentage.

## 🚀 Features
- Upload resume in PDF format
- Extract resume text automatically
- Identify technical skills using NLP
- Compare resume with job description
- Display match percentage
- Clean and responsive UI

## 🛠 Tech Stack
- Python
- Flask
- HTML, CSS, Bootstrap
- Scikit-learn
- PyPDF2

## 📂 Project Structure
- app.py – Main Flask application
- ai/ – Contains all AI and NLP logic
  - resume_parser.py – Extracts text from PDF
  - text_cleaner.py – Cleans extracted text
  - skills.py – Extracts skills from resume
  - matcher.py – Calculates match percentage
- test_upload.html – Frontend upload form
- uploads/ – Stores uploaded resumes
- requirements.txt – Project dependencies

## ⚙️ How to Run the Project
```bash
pip install -r requirements.txt
python app.py
