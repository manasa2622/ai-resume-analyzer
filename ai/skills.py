
def extract_skills(text):
    skills_list = [
        "python", "java", "django", "flask", "mysql", "sql",
        "html", "css", "javascript", "machine learning",
        "deep learning", "cnn", "nlp", "data analysis"
    ]

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills
