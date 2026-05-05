from django.core.management.base import BaseCommand
from project_management.models import Project, Task
from datetime import date


class Command(BaseCommand):
    help = "Load sample Projects and Tasks into the database"

    def handle(self, *args, **options):
        # Clear existing data (optional)
        Task.objects.all().delete()
        Project.objects.all().delete()

        # Create Projects
        project1 = Project.objects.create(
            name="Website Redesign",
            description="A complete overhaul of the company website for better user experience.",
            start_date=date(2025, 1, 10),
            end_date=date(2025, 3, 30),
        )

        project2 = Project.objects.create(
            name="Mobile App Launch",
            description="Develop and release a new mobile app for our e-commerce platform.",
            start_date=date(2025, 2, 1),
            end_date=date(2025, 6, 1),
        )
        project3 = Project.objects.create(
            name="Data Migration Project",
            description="Migrate legacy customer data to the new CRM system.",
            start_date=date(2025, 3, 1),
            end_date=date(2025, 5, 15),
        )
        # STUDENT TODO: Create a third project
        # create a variable called project3 and assign it to a new Project object with the following details:
        # name: "Data Migration Project"
        # description: "Migrate legacy customer data to the new CRM system."
        # start_date: March 1, 2025
        # end_date: May 15, 2025
        

        # Add Tasks for each project
        Task.objects.bulk_create([
            # STUDENT TODO: Create a third task for project3
            # create a Task object with the following details:
            # project: project3
            # title: "Import data into CRM"
            # description: "Load the cleaned data into the new CRM system and verify integrity."
            # assigned_to: "Ian Thompson"
            # status: "Not Started"
            # due_date: May 1, 2025
            Task(
                project=project3,
                title="Import data into CRM",
                description="Load the cleaned data into the new CRM system and verify integrity.",
                assigned_to="Ian Thompson",
                status="Not Started",
                due_date=date(2025, 5, 1),
            ),
            Task(
                project=project1,
                title="Design new homepage layout",
                description="Create a modern homepage layout based on the latest branding guidelines.",
                assigned_to="Alice Johnson",
                status="In Progress",
                due_date=date(2025, 2, 5),
            ),
            Task(
                project=project1,
                title="Implement responsive CSS",
                description="Ensure the website looks great on mobile, tablet, and desktop.",
                assigned_to="Brian Lee",
                status="Not Started",
                due_date=date(2025, 2, 20),
            ),
            Task(
                project=project1,
                title="Deploy to staging",
                description="Push the redesigned website to the staging environment for testing.",
                assigned_to="Clara Gomez",
                status="Pending Review",
                due_date=date(2025, 3, 10),
            ),

            # Project 2 tasks
            Task(
                project=project2,
                title="Setup backend API",
                description="Build Django REST API endpoints for user authentication and products.",
                assigned_to="David Kim",
                status="In Progress",
                due_date=date(2025, 3, 15),
            ),
            Task(
                project=project2,
                title="Create UI mockups",
                description="Design wireframes and mockups for the mobile application screens.",
                assigned_to="Emily Chen",
                status="Completed",
                due_date=date(2025, 2, 28),
            ),
            Task(
                project=project2,
                title="Beta testing",
                description="Coordinate with QA team for user acceptance testing of the app.",
                assigned_to="Frank Martin",
                status="Not Started",
                due_date=date(2025, 5, 10),
            ),

            # Project 3 tasks
            Task(
                project=project3,
                title="Extract legacy data",
                description="Export data from the old SQL Server database into CSV files.",
                assigned_to="George Patel",
                status="Completed",
                due_date=date(2025, 3, 20),
            ),
            Task(
                project=project3,
                title="Transform and clean data",
                description="Clean up inconsistencies and normalize formats for import.",
                assigned_to="Hannah Li",
                status="In Progress",
                due_date=date(2025, 4, 5),
            ),

        ])

        self.stdout.write(self.style.SUCCESS("Sample part 2 data loaded successfully!"))
