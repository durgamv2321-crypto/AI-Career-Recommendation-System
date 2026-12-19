import pandas as pd

# Read resume
with open("resume.txt", "r", encoding="utf-8") as file:
    resume = file.read()

print("===== RESUME CONTENT =====")
print(resume)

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
    "Artificial Intelligence",
    "Deep Learning",
    "PyTorch",
    "Natural Language Processing",
    "Computer Vision",
    "AWS",
    "MLOps"
]

# Extract skills
found_skills = []

for skill in skills:
    if skill.lower() in resume.lower():
        found_skills.append(skill)

print("\n===== RESUME SKILLS =====")

for skill in found_skills:
    print("✓", skill)

print("\nTotal Skills Found:", len(found_skills))


# Load career datasets
job_roles = pd.read_csv("job_roles.csv")
job_skills = pd.read_csv("job_skills.csv")
skills_df = pd.read_csv("skills.csv")


# Convert resume skill names to skill IDs
resume_skill_ids = []

for skill_name in found_skills:
    result = skills_df[
        skills_df["skill_name"].str.lower() == skill_name.lower()
    ]

    if not result.empty:
        resume_skill_ids.append(result.iloc[0]["skill_id"])


# Compare with every career
career_results = []

for index, job in job_roles.iterrows():

    required_skills = job_skills[
        job_skills["job_id"] == job["job_id"]
    ]["skill_id"].tolist()

    matched = set(resume_skill_ids) & set(required_skills)

    if len(required_skills) > 0:
        percentage = (len(matched) / len(required_skills)) * 100
    else:
        percentage = 0

    career_results.append([
        job["job_role"],
        round(percentage, 2)
    ])


# Display career results
career_df = pd.DataFrame(
    career_results,
    columns=["Career", "Resume Match Percentage"]
)

career_df = career_df.sort_values(
    by="Resume Match Percentage",
    ascending=False
)

print("\n===== CAREER RECOMMENDATION FROM RESUME =====")
print(career_df.to_string(index=False))


# Best career
best = career_df.iloc[0]

print("\n===== BEST CAREER =====")
print("Career:", best["Career"])
print("Match:", best["Resume Match Percentage"], "%")

# Skill Gap Report

best_job_id = job_roles[
    job_roles["job_role"] == best["Career"]
].iloc[0]["job_id"]

required_skills = job_skills[
    job_skills["job_id"] == best_job_id
]["skill_id"].tolist()

# Skills the student is missing
missing_skills = set(required_skills) - set(resume_skill_ids)

print("\n===== SKILLS YOU NEED =====")

for skill_id in missing_skills:
    skill_name = skills_df[
        skills_df["skill_id"] == skill_id
    ]["skill_name"].iloc[0]

    print("→", skill_name)

print("\nTotal Skills to Learn:", len(missing_skills))
# Learning Priority

print("\n===== LEARNING PRIORITY =====")

priority = []

for skill_id in missing_skills:
    skill_name = skills_df[
        skills_df["skill_id"] == skill_id
    ]["skill_name"].iloc[0]

    priority.append(skill_name)

for i, skill in enumerate(priority, start=1):
    print(f"{i}. {skill}")