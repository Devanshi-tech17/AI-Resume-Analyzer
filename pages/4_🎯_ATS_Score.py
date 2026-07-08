import streamlit as st

from utils.extractor import extract_skills
from utils.ats import calculate_ats_score

st.title("🎯 ATS Score")

if "resume_text" not in st.session_state:

    st.warning("Upload a resume first.")

    st.stop()

resume_text = st.session_state["resume_text"]

skills = extract_skills(resume_text)

score, suggestions = calculate_ats_score(
    resume_text,
    skills
)

st.progress(score / 100)

st.metric(
    "ATS Score",
    f"{score}/100"
)

st.subheader("Suggestions")

for item in suggestions:
    st.warning(item)