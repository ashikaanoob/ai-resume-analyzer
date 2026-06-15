import streamlit as st
import pdfplumber

st.title("AI Resume Analyzer")

skills_db = [
    "Python",
    "Django",
    "React",
    "Node.js",
    "MongoDB",
    "MySQL",
    "SQLite",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Scikit-Learn",
    "Git",
    "GitHub",
    "Streamlit"
]

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

    found_skills = []

    for skill in skills_db:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    st.subheader("Skills Found")

    st.write(found_skills)

    st.subheader("Total Skills")

    st.success(len(found_skills))
    st.subheader("Job Description")

job_description = st.text_area(
    "Paste Job Description Here"
)

if job_description:

    matched_skills = []

    for skill in skills_db:

        if (
            skill.lower() in text.lower()
            and skill.lower() in job_description.lower()
        ):
            matched_skills.append(skill)

    match_percentage = (
        len(matched_skills)
        / len(skills_db)
    ) * 100

    st.subheader("Matched Skills")

    st.write(matched_skills)

    st.subheader("Match Percentage")

    st.success(
        f"{match_percentage:.2f}%"
    )

    missing_skills = []

    for skill in skills_db:

        if (
            skill.lower() in job_description.lower()
            and skill.lower() not in text.lower()
        ):
            missing_skills.append(skill)

    st.subheader("Missing Skills")

    st.warning(missing_skills)