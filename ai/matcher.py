def match_resume_job(resume_text, job_text):
    if not resume_text or not job_text:
        return 0.0

    resume_words = set(resume_text.split())
    job_words = set(job_text.lower().split())

    matched = resume_words.intersection(job_words)
    score = (len(matched) / len(job_words)) * 100

    return round(score, 2)
