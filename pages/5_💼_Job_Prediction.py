import streamlit as st

from utils.extractor import extract_skills
from utils.predictor import predict_jobs

st.title("💼 Job Role Prediction")

if "resume_text" not in st.session_state:

    st.warning("Please upload your resume first.")

    st.stop()

resume_text = st.session_state["resume_text"]

skills = extract_skills(resume_text)

jobs = predict_jobs(skills)

st.subheader("🎯 Recommended Job Roles")

for role, score in jobs:

    st.write(f"### {role}")

    st.progress(score / 100)

    st.write(f"Match Score : **{score}%**")

    st.divider()