def calculate_ats_score(resume_text, skills):

    score = 0
    suggestions = []

    # Length check
    if len(resume_text) > 300:
        score += 20
    else:
        suggestions.append("Increase the content of your resume.")

    # Skills check
    if len(skills) >= 5:
        score += 30
    else:
        suggestions.append("Add more technical skills.")

    # Email check
    if "@" in resume_text:
        score += 10
    else:
        suggestions.append("Add a professional email address.")

    # Phone check
    if any(ch.isdigit() for ch in resume_text):
        score += 10
    else:
        suggestions.append("Add your phone number.")

    # Projects check
    if "project" in resume_text.lower():
        score += 15
    else:
        suggestions.append("Include your projects.")

    # Education check
    if "education" in resume_text.lower():
        score += 15
    else:
        suggestions.append("Include your education section.")

    return score, suggestions