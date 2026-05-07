import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer")
st.markdown("---")
st.write("Upload your resume and get skill analysis.")

uploaded_file = st.file_uploader("Upload Resume PDF", type="pdf")

skills = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Git",
    "Machine Learning",
    "Data Structures",
    "React"
]

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    st.subheader("Resume Analysis")

    found_skills = []

    score = 0

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)
            score += 10

    st.success(f"Resume Score: {score}/100")

    st.write("### Skills Detected")
    st.write(found_skills)

    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    st.write("### Suggested Skills")
    st.write(missing_skills)