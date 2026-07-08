import streamlit as st

from utils.extractor import extract_skills
from utils.predictor import predict_jobs
from utils.recommender import skill_gap

st.title("📈 Skill Gap Analysis")

if "resume_text" not in st.session_state:
    st.warning("Please upload your resume first.")
    st.stop()

resume_text = st.session_state["resume_text"]

skills = extract_skills(resume_text)

jobs = predict_jobs(skills)

roles = [job[0] for job in jobs]

selected_role = st.selectbox(
    "🎯 Select Your Target Job",
    roles
)

have, missing = skill_gap(skills, selected_role)

col1, col2 = st.columns(2)

with col1:
    st.subheader("✅ Skills You Have")

    if have:
        for skill in have:
            st.success(skill)
    else:
        st.info("No matching skills found.")

with col2:
    st.subheader("❌ Missing Skills")

    if missing:
        for skill in missing:
            st.error(skill)
    else:
        st.success("You already have all the required skills!")

st.divider()

st.subheader("📚 Recommended Learning")

if missing:
    for skill in missing:
        st.write(f"• Learn **{skill}**")
else:
    st.success("Your profile is well matched for this role.")