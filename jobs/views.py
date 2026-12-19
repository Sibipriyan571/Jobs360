
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .services import calculate_match_score, analyze_skill_gap
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.db.models import Q
from .models import Job


def home(request):

    all_jobs = Job.objects.filter(
        is_active=True
    ).order_by('-posted_at')

    # Total active jobs
    total_jobs = all_jobs.count()

    # Total unique companies
    companies_count = all_jobs.values(
        'company'
    ).distinct().count()

    # Get candidate skills
    user_skills = request.GET.get('user_skills', '').strip()

    # Calculate match scores before pagination
    job_list = list(all_jobs)

    for job in job_list:
        job.match_score, job.matched_skills = calculate_match_score(
            user_skills,
            job.skills
        )
        job.missing_skills = analyze_skill_gap(
            user_skills,
            job.skills
        )[1]

    # Sort all jobs by match score
    if user_skills:
        job_list.sort(
            key=lambda job: job.match_score,
            reverse=True
        )

    # Pagination
    paginator = Paginator(job_list, 10)

    page_number = request.GET.get('page')
    jobs = paginator.get_page(page_number)

    # Preserve search parameters
    query_params = request.GET.copy()
    query_params.pop('page', None)
    query_string = query_params.urlencode()

    return render(request, 'jobs/home.html', {
        'jobs': jobs,
        'total_jobs': total_jobs,
        'companies_count': companies_count,
        'page_obj': jobs,
        'query_string': query_string,
        'user_skills': user_skills,
    })


def search_jobs(request):

    keyword = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()
    job_type = request.GET.get('job_type', '').strip()
    category = request.GET.get('category', '').strip()
    experience = request.GET.get('experience', '').strip()
    min_salary = request.GET.get('min_salary', '').strip()
    max_salary = request.GET.get('max_salary', '').strip()

    # Get active jobs
    jobs = Job.objects.filter(is_active=True)

    # Keyword filter
    if keyword:
        jobs = jobs.filter(
            Q(title__icontains=keyword) |
            Q(company__icontains=keyword) |
            Q(skills__icontains=keyword)
        )

    # Location filter
    if location:
        if location.lower() in ['bangalore', 'bengaluru']:
            jobs = jobs.filter(
                Q(location__icontains='Bangalore') |
                Q(location__icontains='Bengaluru')
            )
        else:
            jobs = jobs.filter(location__icontains=location)

    # Job type filter
    if job_type:
        jobs = jobs.filter(job_type__iexact=job_type)

    # Category filter
    if category:
        jobs = jobs.filter(category__iexact=category)

    # Experience filter
    if experience:
        jobs = jobs.filter(experience__iexact=experience)

    # Minimum salary filter
    if min_salary:
        min_salary_rupees = int(float(min_salary) * 100000)
        jobs = jobs.filter(max_salary__gte=min_salary_rupees)

    # Maximum salary filter
    if max_salary:
        max_salary_rupees = int(float(max_salary) * 100000)
        jobs = jobs.filter(min_salary__lte=max_salary_rupees)

    # Order by posting date initially
    jobs = jobs.order_by('-posted_at')

    # Total filtered jobs
    total_jobs = jobs.count()

    # Get candidate skills
    user_skills = request.GET.get('user_skills', '').strip()

    # Calculate match scores before pagination
    job_list = list(jobs)

    for job in job_list:
        job.match_score, job.matched_skills = calculate_match_score(
            user_skills,
            job.skills
        )

    # Sort by highest match score
    if user_skills:
        job_list.sort(
            key=lambda job: job.match_score,
            reverse=True
        )

    # Pagination
    paginator = Paginator(job_list, 10)

    page_number = request.GET.get('page')
    jobs = paginator.get_page(page_number)

    # Preserve search parameters
    query_params = request.GET.copy()
    query_params.pop('page', None)
    query_string = query_params.urlencode()

    return render(request, 'jobs/home.html', {
        'jobs': jobs,
        'keyword': keyword,
        'location': location,
        'job_type': job_type,
        'category': category,
        'experience': experience,
        'min_salary': min_salary,
        'max_salary': max_salary,
        'total_jobs': total_jobs,
        'page_obj': jobs,
        'query_string': query_string,
        'user_skills': user_skills,
    })



def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your account has been created successfully! Please login.'
            )

            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'jobs/register.html', {
        'form': form
    })
