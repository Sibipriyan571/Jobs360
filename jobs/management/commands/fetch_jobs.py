
from django.core.management.base import BaseCommand
from jobs.services import fetch_multiple_roles, save_jobs


class Command(BaseCommand):

    help = "Fetch IT jobs from Adzuna"

    def handle(self, *args, **kwargs):

        self.stdout.write("Starting job collection...")

        jobs = fetch_multiple_roles(location="Bangalore")

        self.stdout.write(
            f"Total jobs collected: {len(jobs)}"
        )

        created = save_jobs(jobs)

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully saved {created} new jobs!"
            )
        )
