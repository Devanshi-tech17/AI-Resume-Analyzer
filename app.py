import streamlit as st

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

    st.write("**File Name:**", uploaded_file.name)

    st.info("Resume analysis will be available in the next step.")