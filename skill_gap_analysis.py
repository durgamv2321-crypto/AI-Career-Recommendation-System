import pandas as pd
# Load datasets
students = pd.read_csv("students.csv")
student_skills = pd.read_csv("student_skills.csv")
skills = pd.read_csv("skills.csv")
job_roles = pd.read_csv("job_roles.csv")
job_skills = pd.read_csv("job_skills.csv")
# Select a student
student_id = "ST001"
# Get student information
student = students[students["student_id"] == student_id].iloc[0]
print("Student Name:", student["student_name"])
print("Branch:", student["branch"])
# Get target career
job_id = student["target_job_id"]
job = job_roles[job_roles["job_id"] == job_id].iloc[0]

print("Target Career:", job["job_role"])
# Get student's skills
my_skills = student_skills[
    student_skills["student_id"] == student_id
]["skill_id"].tolist()
# Get required skills
required_skills = job_skills[
    job_skills["job_id"] == job_id
]["skill_id"].tolist()
# Find matched and missing skills
matched = set(my_skills) & set(required_skills)
missing = set(required_skills) - set(my_skills)
print("\nMatched Skills:")
for skill_id in matched:
    name = skills[skills["skill_id"] == skill_id]["skill_name"].iloc[0]
    print("✓", name)
print("\nMissing Skills:")
for skill_id in missing:
    name = skills[skills["skill_id"] == skill_id]["skill_name"].iloc[0]
    print("✗", name)
# Calculate match percentage
match_percentage = (len(matched) / len(required_skills)) * 100
print("\nCareer Match:", round(match_percentage, 2), "%")
# Skill recommendations
print("\nRecommended Skills to Learn:")
for skill_id in missing:
    name = skills[skills["skill_id"] == skill_id]["skill_name"].iloc[0]
    print("→ Learn", name)
    # Career Recommendation
print("\n===== CAREER RECOMMENDATION =====")
career_results = []
for index, job in job_roles.iterrows():
    job_id = job["job_id"]
    # Get required skills for this career
    required = job_skills[
        job_skills["job_id"] == job_id
    ]["skill_id"].tolist()
    # Find matched skills
    matched_skills = set(my_skills) & set(required)
    # Calculate match percentage
    percentage = (len(matched_skills) / len(required)) * 100
    career_results.append(
        [job["job_role"], round(percentage, 2)]
    )
# Convert results into a table
career_df = pd.DataFrame(
    career_results,
    columns=["Career", "Match Percentage"]
)
# Sort from highest to lowest
career_df = career_df.sort_values(
    by="Match Percentage",
    ascending=False
)
print(career_df.to_string(index=False))
print("\nBest Career Recommendation:")
print("→", career_df.iloc[0]["Career"])
print("→ Match:", career_df.iloc[0]["Match Percentage"], "%")
# Proficiency-Based Career Score

print("\n===== PROFICIENCY-BASED SCORE =====")

proficiency_results = []

# Get student's skill proficiency
student_data = student_skills[
    student_skills["student_id"] == student_id
]

for index, job in job_roles.iterrows():

    job_id = job["job_id"]

    # Required skills for this career
    required = job_skills[
        job_skills["job_id"] == job_id
    ]["skill_id"].tolist()

    total_score = 0

    for skill_id in required:

        student_skill = student_data[
            student_data["skill_id"] == skill_id
        ]

        if not student_skill.empty:
            proficiency = student_skill.iloc[0]["proficiency_1_to_5"]

            # Convert proficiency to percentage
            total_score += (proficiency / 5) * 100

    # Calculate final score
    if len(required) > 0:
        score = total_score / len(required)
    else:
        score = 0

    proficiency_results.append(
        [job["job_role"], round(score, 2)]
    )

# Create result table
proficiency_df = pd.DataFrame(
    proficiency_results,
    columns=["Career", "Proficiency Score"]
)

# Sort highest to lowest
proficiency_df = proficiency_df.sort_values(
    by="Proficiency Score",
    ascending=False
)

print(proficiency_df.to_string(index=False))

print("\nBest Career Based on Proficiency:")
print("→", proficiency_df.iloc[0]["Career"])
print("→ Score:", proficiency_df.iloc[0]["Proficiency Score"], "%")
