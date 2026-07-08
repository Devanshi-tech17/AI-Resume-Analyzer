import streamlit as st

st.title("🚀 AI Resume Analyzer & Career Navigator")

st.markdown("""
### Analyze • Improve • Get Hired

Welcome to the AI Resume Analyzer.

This application helps you:

- 📄 Analyze your Resume
- 📊 Calculate ATS Score
- 🎯 Predict Job Roles
- 📈 Find Skill Gaps
- 📚 Get Learning Recommendations
- 📥 Download a Resume Report
""")

st.divider()

col1, col2, col3 = st.columns(3)

col1.metric("📄 Resume Analysis", "✔")
col2.metric("📊 ATS Score", "✔")
col3.metric("🎯 Job Prediction", "✔")