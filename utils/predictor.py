from pathlib import Path
import pandas as pd

# Get the project root folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Path to datasets/jobs.csv
DATASET_PATH = BASE_DIR / "datasets" / "jobs.csv"
print("BASE_DIR:", BASE_DIR)
print("DATASET_PATH:", DATASET_PATH)
print("EXISTS:", DATASET_PATH.exists())


def predict_jobs(user_skills):

    df = pd.read_csv(DATASET_PATH)

    results = []

    user_skills = [skill.lower() for skill in user_skills]

    for _, row in df.iterrows():

        role = row["Role"]

        required = [
            skill.strip().lower()
            for skill in row["Skills"].split(",")
        ]

        matched = len(set(user_skills) & set(required))

        percentage = round((matched / len(required)) * 100)

        results.append((role, percentage))

    results.sort(key=lambda x: x[1], reverse=True)

    return results