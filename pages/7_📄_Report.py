import streamlit as st

from utils.extractor import (
    extract_name,
    extract_email,
    extract_phone,
    extract_skills
)

st.title("📄 Resume Report")

if "resume_text" not in st.session_state:
    st.warning("Please upload your resume first.")
    st.stop()

resume_text = st.session_state["resume_text"]

name = extract_name(resume_text)
email = extract_email(resume_text)
phone = extract_phone(resume_text)
skills = extract_skills(resume_text)

st.subheader("👤 Personal Details")

st.write("**Name:**", name)
st.write("**Email:**", email)
st.write("**Phone:**", phone)

st.divider()

st.subheader("🛠 Skills")

if skills:
    for skill in skills:
        st.write("✅", skill)
else:
    st.warning("No skills found.")

st.divider()

st.success("🎉 Resume analysis completed successfully!")

st.download_button(
    label="📥 Download Resume Report",
    data=resume_text,
    file_name="resume_report.txt",
    mime="text/plain"
)