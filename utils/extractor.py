import re

# List of common technical skills
SKILLS = [
    "Python", "Java", "C", "C++", "HTML", "CSS", "JavaScript",
    "React", "Node.js", "SQL", "MySQL", "MongoDB",
    "Pandas", "NumPy", "Matplotlib", "Seaborn",
    "Scikit-learn", "TensorFlow", "Keras",
    "Machine Learning", "Deep Learning",
    "Git", "GitHub", "Docker", "Flask", "Django",
    "Streamlit", "Power BI", "Excel"
]


def extract_email(text):
    pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


def extract_phone(text):
    pattern = r'(\+91[\-\s]?)?[6-9]\d{9}'
    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"



def extract_name(text):
    # Look for "Name: John Doe"
    match = re.search(r"Name\s*:\s*([A-Za-z ]+)", text, re.IGNORECASE)

    if match:
        return match.group(1).strip()

    # Fallback
    lines = text.split("\n")

    for line in lines:
        line = line.strip()

        if (
            len(line.split()) <= 3
            and line.isalpha()
            and line.lower() not in ["resume", "education", "skills"]
        ):
            return line

    return "Not Found"


def extract_skills(text):

    found = []

    lower_text = text.lower()

    for skill in SKILLS:

        if skill.lower() in lower_text:
            found.append(skill)

    return sorted(set(found))