from skills import SKILLS
from jobs import JOB_ROLES

file = open("resume.txt", "r")
resume_text = file.read().lower()
file.close()

found_skills = []

for skill in SKILLS:
    if skill in resume_text:
        found_skills.append(skill)

print("Skills found:", found_skills)

recommended_jobs = []

for job, required_skills in JOB_ROLES.items():
    count = 0
    for skill in required_skills:
        if skill in found_skills:
            count += 1
    if count >= 2:
        recommended_jobs.append(job)

print("Recommended Jobs:", recommended_jobs)

print("\nMissing Skills Suggestion:")

for job in recommended_jobs:
    required = JOB_ROLES[job]
    missing = []

    for skill in required:
        if skill not in found_skills:
            missing.append(skill)

    if missing:
        print(f"For {job}, you should learn: {missing}")
    else:
        print(f"For {job}, you already have all required skills! For Machine Learning Engineer, you should learn: ['machine learning]")