import streamlit as st
import pandas as pd
from pypdf import PdfReader

st.title("AI Career Recommendation System")

st.write("Upload your resume below.")

# Upload PDF resume
uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf"]
)

if uploaded_file is not None:

    # Read PDF
    pdf_reader = PdfReader(uploaded_file)

    resume = ""

    for page in pdf_reader.pages:
        text = page.extract_text()

        if text:
            resume += text + "\n"

    # Show resume content
    st.subheader("===== RESUME CONTENT =====")
    st.text(resume)

    # Load datasets
    job_roles = pd.read_csv("job_roles.csv")
    job_skills = pd.read_csv("job_skills.csv")
    skills_df = pd.read_csv("skills.csv")

    # Skills to detect
    skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "GitHub",
        "TensorFlow",
        "Data Science",
        "Artificial Intelligence"
    ]

    # Find skills
    found_skills = []

    for skill in skills:
        if skill.lower() in resume.lower():
            found_skills.append(skill)

    # Resume skills
    st.subheader("===== RESUME SKILLS =====")

    for skill in found_skills:
        st.write("✓", skill)

    st.write("Total Skills Found:", len(found_skills))

    # Career recommendation
    career_scores = []

    for _, role in job_roles.iterrows():

        required_skill_ids = job_skills[
            job_skills["job_id"] == role["job_id"]
        ]["skill_id"].tolist()

        required_skills = skills_df[
            skills_df["skill_id"].isin(required_skill_ids)
        ]["skill_name"].tolist()

        matched = 0

        for skill in required_skills:
            if skill.lower() in resume.lower():
                matched += 1

        if len(required_skills) > 0:
            match_percentage = (
                matched / len(required_skills)
            ) * 100
        else:
            match_percentage = 0

        career_scores.append({
            "Career": role["job_role"],
            "Resume Match Percentage": round(
                match_percentage, 2
            )
        })

    career_df = pd.DataFrame(career_scores)

    st.subheader("===== CAREER RECOMMENDATION =====")
    st.text(career_df.to_string(index=False))
    # Best career
    best = career_df.loc[
        career_df["Resume Match Percentage"].idxmax()
    ]

    st.subheader("===== BEST CAREER =====")

    st.success(
        f"Career: {best['Career']}\n\n"
        f"Match: {best['Resume Match Percentage']} %"
    )

    # Find required skills for best career
    best_job_id = job_roles[
        job_roles["job_role"] == best["Career"]
    ].iloc[0]["job_id"]

    required_skill_ids = job_skills[
        job_skills["job_id"] == best_job_id
    ]["skill_id"].tolist()

    # Find missing skills
    missing_skills = []

    for skill_id in required_skill_ids:

        skill_name = skills_df[
            skills_df["skill_id"] == skill_id
        ]["skill_name"].iloc[0]

        if skill_name.lower() not in resume.lower():
            missing_skills.append(skill_name)

    st.subheader("===== SKILLS YOU NEED =====")

    for skill in missing_skills:
        st.write("→", skill)

    st.write(
        "Total Skills to Learn:",
        len(missing_skills)
    )

    # Learning priority
    st.subheader("===== LEARNING PRIORITY =====")

    for i, skill in enumerate(
        missing_skills, start=1
    ):
        st.write(f"{i}. {skill}")