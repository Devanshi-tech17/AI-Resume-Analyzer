import streamlit as st

from utils.extractor import (
    extract_name,
    extract_email,
    extract_phone,
    extract_skills
)

st.title("📊 Resume Analysis")

if "resume_text" not in st.session_state:

    st.warning("Please upload your resume first.")

    st.stop()

resume_text = st.session_state["resume_text"]

name = extract_name(resume_text)
email = extract_email(resume_text)
phone = extract_phone(resume_text)
skills = extract_skills(resume_text)

col1, col2 = st.columns(2)

with col1:

    st.subheader("👤 Name")
    st.success(name)

    st.subheader("📧 Email")
    st.success(email)

with col2:

    st.subheader("📱 Phone")
    st.success(phone)

st.subheader("🛠 Skills")

if skills:

    for skill in skills:
        st.write("✅", skill)

else:
    st.warning("No skills detected.")