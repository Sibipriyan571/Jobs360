# Jobs360 – Smart Job Listing Platform

Jobs360 is a Django-based job listing platform designed to help job seekers discover relevant job opportunities and understand how well their skills match job requirements.

## Features

- Browse job listings
- Search jobs by title, company, and skills
- Filter jobs and navigate paginated results
- User registration, login, and logout
- Smart Job Match Score
- Skill Gap Analyzer
- Job information including salary, experience, and application links

## Technologies Used

- Python
- Django
- SQLite
- HTML, CSS, and JavaScript
- Adzuna API

## Screenshots

### Homepage
![Jobs360 Homepage](screenshots/home.png)

### Job Search
![Job Search](screenshots/search.png)

### Login Page
![Login Page](screenshots/login.png)

### Register Page
![Register Page](screenshots/register.png)

## Project Setup

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd Jobs360
   ```

3. Create and activate a virtual environment on Windows:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file using `.env.example` as a guide. Add your own secret key and Adzuna API credentials. Never upload your actual `.env` file.

6. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/` in your browser.

## Environment Variables

Configure these variables in your local `.env` file:

- `DJANGO_SECRET_KEY`
- `DEBUG`
- `ADZUNA_APP_ID`
- `ADZUNA_APP_KEY`

## Developer

Created as a personal Python and Django learning project.