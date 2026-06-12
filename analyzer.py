from skills import skills_list

def analyze_resume(text):

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    score = len(found_skills) * 10

    if score > 100:
        score = 100

    missing_skills = list(
        set(skills_list) - set(found_skills)
    )

    return found_skills, missing_skills, score