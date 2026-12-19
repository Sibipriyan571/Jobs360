from django.db import models

# Create your models here.


class Job(models.Model):

    title = models.CharField(max_length=200)

    company = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    job_type = models.CharField(max_length=100)
    category = models.CharField(
    max_length=100,
    default="Other"
    )

    description = models.TextField()

    skills = models.TextField()

    salary = models.CharField(max_length=100, blank=True)

    min_salary = models.PositiveIntegerField(null=True, blank=True)

    max_salary = models.PositiveIntegerField(null=True, blank=True)

    experience = models.CharField(max_length=100, default="Not specified")

    apply_url = models.URLField()

    source_url = models.URLField(blank=True)

    posted_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    @property
    def salary_display(self):
        if self.min_salary is not None and self.max_salary is not None:
            minimum = self.min_salary / 100000
            maximum = self.max_salary / 100000

            return f"₹{minimum:g} - ₹{maximum:g} LPA"

        return "Salary Not Disclosed"

    def __str__(self):
        return self.title
