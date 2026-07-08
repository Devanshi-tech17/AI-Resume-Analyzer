import streamlit as st

from utils.parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)

st.title("📤 Upload Resume")

uploaded_file = st.file_uploader(
    "Upload PDF or DOCX Resume",
    type=["pdf", "docx"]
)

if uploaded_file:

    if uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)

    else:
        resume_text = extract_text_from_docx(uploaded_file)

    st.session_state["resume_text"] = resume_text

    st.success("Resume uploaded successfully!")

    st.text_area(
        "Extracted Resume",
        resume_text,
        height=300
    )