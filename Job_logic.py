
# Job360 - Backend Logic

# Store job information
jobs = [
    {
        "title": "Python Developer",
        "company": "Infosys",
        "location": "Bangalore",
        "skills": ["Python", "SQL", "Django"],
        "apply_link": "https://www.infosys.com/careers/"
    },
    {
        "title": "Data Analyst",
        "company": "TCS",
        "location": "Bangalore",
        "skills": ["Python", "SQL", "Excel"],
        "apply_link": "https://www.tcs.com/careers"
    }
]

# Display all jobs
for job in jobs:
    print("Job Title:", job["title"])
    print("Company:", job["company"])
    print("Location:", job["location"])
    print("--------------------")


def search_jobs(search_term):
    for job in jobs:

        if search_term.lower() in job["title"].lower():

            print("Job Found")
            print("Job Title:", job["title"])
            print("Company:", job["company"])
            print("Location:", job["location"])
            print("--------------------")


def filter_by_location(location):

    found = False

    for job in jobs:

        if location.lower() in job["location"].lower():

            print("Job Found")
            print("Job Title:", job["title"])
            print("Company:", job["company"])
            print("Location:", job["location"])
            print("--------------------")

            found = True
    if not found:

        print("No jobs found in", location)


# Search jobs by skills

def filter_by_skills(skill):

    found = False

    for job in jobs:

        if skill.lower() in [s.lower() for s in job["skills"]]:

            print("Matching Job Found!")
            print("Title:", job["title"])
            print("Company:", job["company"])
            print("Required Skills:", job["skills"])
            print("Location:", job["location"])
            print("-------------------")

            found = True

    if not found:
        print("No jobs found for this skill.")


# Job360 - User Input Search

def search_jobs_by_user():

    search_term = input("Enter job title: ")

    found = False

    for job in jobs:

        if search_term.lower() in job["title"].lower():

            print("\nJob Found!")
            print("Title:", job["title"])
            print("Company:", job["company"])
            print("Location:", job["location"])
            print("Skills:", job["skills"])

            found = True

    if not found:
        print("No matching jobs found.")


print("Welcome to Job360!")


def job_menu():

    while True:
        print("\n===== JOB360 =====")
        print("1. Search by Job Title")
        print("2. Search by Location")
        print("3. Search by Skills")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            search = input("Enter job title: ")
            search_jobs(search)

        elif choice == "2":
            location = input("Enter location: ")
            filter_by_location(location)

        elif choice == "3":
            skill = input("Enter skill: ")
            filter_by_skills(skill)

        elif choice == "4":
            print("Thank you for using Job360!")
            break

        else:
            print("Invalid choice. Try again.")


job_menu()
