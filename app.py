import streamlit as st
from utils.parser import extract_text_from_pdf, extract_text_from_docx

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ----------------------------
# Header
# ----------------------------
st.title("📄 AI Resume Analyzer & Career Navigator")

st.markdown("""
### Analyze • Improve • Get Hired

Welcome to the **AI Resume Analyzer**.

Upload your resume and get:

- 📊 ATS Score
- 🎯 Job Role Prediction
- 🛠️ Skill Analysis
- 📈 Resume Improvement Tips
- 📚 Career Roadmap
""")

st.divider()

# ----------------------------
# Resume Upload
# ----------------------------
uploaded_file = st.file_uploader(
    "📤 Upload Your Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)


if uploaded_file is not None:

    st.success("✅ Resume uploaded successfully!")

    st.write("### File Details")

    st.write("**Filename:**", uploaded_file.name)

    # Extract Text
    if uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)

    else:
        resume_text = extract_text_from_docx(uploaded_file)

    st.subheader("📄 Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=350
    )