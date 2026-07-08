import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "datasets" / "jobs.csv"


def skill_gap(user_skills, target_role):

    df = pd.read_csv(DATASET_PATH)

    row = df[df["Role"] == target_role]

    if row.empty:
        return [], []

    required_skills = [
        skill.strip()
        for skill in row.iloc[0]["Skills"].split(",")
    ]

    user_skills_lower = [skill.lower() for skill in user_skills]

    have = []
    missing = []

    for skill in required_skills:
        if skill.lower() in user_skills_lower:
            have.append(skill)
        else:
            missing.append(skill)

    return have, missing