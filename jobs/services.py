import re
import time
from .models import Job
import requests
from django.conf import settings


def classify_job(title):

    title = title.lower()

    if any(word in title for word in ["python", "django"]):
        return "Python"

    elif any(word in title for word in ["java", "spring boot"]):
        return "Java"

    elif any(word in title for word in ["data analyst", "data analytics", "business analyst"]):
        return "Data Analytics"

    elif any(word in title for word in ["machine learning", "ai engineer", "artificial intelligence"]):
        return "AI/ML"

    elif any(word in title for word in ["react", "frontend", "front end", "backend", "back end", "full stack", "web developer"]):
        return "Web Development"

    elif any(word in title for word in ["devops", "cloud engineer"]):
        return "Cloud & DevOps"

    elif any(word in title for word in ["tester", "testing", "qa engineer", "quality assurance"]):
        return "Testing & QA"

    elif any(word in title for word in ["sql", "database administrator"]):
        return "Database"

    elif any(word in title for word in ["software developer", "software engineer"]):
        return "Software Development"

    else:
        return "Other"




import time
import requests
from django.conf import settings


def fetch_jobs(keyword="", location="Bangalore", page=1):

    app_id = settings.ADZUNA_APP_ID
    app_key = settings.ADZUNA_APP_KEY

    url = f"https://api.adzuna.com/v1/api/jobs/in/search/{page}"

    params = {
        "app_id": app_id,
        "app_key": app_key,
        "what": keyword,
        "where": location,
        "results_per_page": 50,
    }

    for attempt in range(3):

        try:
            response = requests.get(
                url,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return data.get("results", [])

        except requests.RequestException as error:

            if attempt == 2:
                raise

            print(f"Request failed: {error}")
            print("Retrying in 5 seconds...")

            time.sleep(5)




def fetch_multiple_roles(location="Bangalore"):

    roles = [
        "Python Developer",
        "Django Developer",
        "Java Developer",
        "Full Stack Developer",
        "Frontend Developer",
        "Backend Developer",
        "Software Developer",
        "Data Analyst",
        "Data Scientist",
        "Machine Learning Engineer",
        "AI Engineer",
        "SQL Developer",
        "DevOps Engineer",
        "Cloud Engineer",
        "Software Tester",
        "QA Engineer",
        "Web Developer",
        "React Developer",
        "Node.js Developer",
        "Data Engineer",
    ]

    all_jobs = []

    for role in roles:

        try:
            role_jobs = []

            for page in range(1, 4):

                jobs = fetch_jobs(
                    keyword=role,
                    location=location,
                    page=page
                )

                if not jobs:
                    break

                role_jobs.extend(jobs)

            all_jobs.extend(role_jobs)

            print(f"{role}: {len(role_jobs)} jobs found")

        except requests.RequestException as error:
            print(f"Error fetching {role}: {error}")

    return all_jobs

def extract_skills(description, title=""):

    text = f"{title} {description}".lower()

    skill_list = [
        "Python",
        "Django",
        "Flask",
        "FastAPI",
        "Java",
        "Spring Boot",
        "JavaScript",
        "TypeScript",
        "React",
        "Angular",
        "Vue.js",
        "Node.js",
        "Express.js",
        "HTML",
        "CSS",
        "SQL",
        "MySQL",
        "PostgreSQL",
        "MongoDB",
        "Oracle",
        "AWS",
        "Azure",
        "Google Cloud",
        "Docker",
        "Kubernetes",
        "Git",
        "Linux",
        "Power BI",
        "Tableau",
        "Excel",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "TensorFlow",
        "PyTorch",
        "Machine Learning",
        "Deep Learning",
        "Data Analysis",
        "NLP",
        "Computer Vision",
    ]

    found_skills = []

    for skill in skill_list:

        if skill.lower() in text:
            found_skills.append(skill)

    return ", ".join(found_skills) if found_skills else "Not specified"

def calculate_match_score(user_skills, job_skills):

    if not user_skills or not job_skills:
        return 0, []

    user_skill_list = [
        skill.strip().lower()
        for skill in user_skills.split(",")
    ]

    job_skill_list = [
        skill.strip().lower()
        for skill in job_skills.split(",")
        if skill.strip() and skill.lower() != "not specified"
    ]

    if not job_skill_list:
        return 0, []

    matched_skills = [
        skill for skill in job_skill_list
        if skill in user_skill_list
    ]

    score = round(
        (len(matched_skills) / len(job_skill_list)) * 100
    )

    return score, matched_skills


def analyze_skill_gap(user_skills, job_skills):

    if not user_skills or not job_skills:
        return [], []

    user_skill_list = [
        skill.strip().lower()
        for skill in user_skills.split(",")
        if skill.strip()
    ]

    job_skill_list = [
        skill.strip().lower()
        for skill in job_skills.split(",")
        if skill.strip() and skill.lower() != "not specified"
    ]

    matched_skills = [
        skill for skill in job_skill_list
        if skill in user_skill_list
    ]

    missing_skills = [
        skill for skill in job_skill_list
        if skill not in user_skill_list
    ]

    return matched_skills, missing_skills


def save_jobs(jobs):

    created_count = 0

    for job in jobs:

        title = job.get("title", "")
        company = job.get("company", {}).get("display_name", "")
        location = job.get("location", {}).get("display_name", "")
        apply_url = job.get("redirect_url", "")

        if not title or not company or not apply_url:
            continue

        job_type = (
            job.get("contract_time")
            or job.get("contract_type")
            or "Not specified"
        )

        salary_min_raw = job.get("salary_min")
        salary_max_raw = job.get("salary_max")

        salary_min = (
            int(float(salary_min_raw))
            if salary_min_raw not in (None, "")
            else None
        )

        salary_max = (
            int(float(salary_max_raw))
            if salary_max_raw not in (None, "")
            else None
        )

        if salary_min is not None and salary_min <= 0:
            salary_min = None

        if salary_max is not None and salary_max <= 0:
            salary_max = None

        salary = ""

        if salary_min is not None or salary_max is not None:
            salary = (
                f"{salary_min if salary_min is not None else ''} - "
                f"{salary_max if salary_max is not None else ''}"
            )

        obj, created = Job.objects.update_or_create(
            title=title,
            company=company,
            location=location,

            defaults={
                "job_type": job_type,
                "category": classify_job(title),
                "description": job.get("description", ""),
                "skills": extract_skills(
                    job.get("description", ""),
                    title
                ),
                "salary": salary,
                "min_salary": salary_min,
                "max_salary": salary_max,
                "apply_url": apply_url,
                "source_url": apply_url,
                "is_active": True,
            }
        )

        if created:
            created_count += 1

    return created_count



