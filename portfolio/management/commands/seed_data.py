from django.core.management.base import BaseCommand
from portfolio.models import SiteProfile, Skill, Project, Education, Certification


class Command(BaseCommand):
    help = "Load portfolio content from the resume (safe to re-run)."

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true", help="Erase current content and reload the resume defaults")

    def handle(self, *args, **opts):
        SiteProfile.load()
        if Project.objects.exists() and not opts["reset"]:
            self.stdout.write("Content already exists, so nothing was changed. Use --reset to overwrite your edits.")
            return
        for M in (Skill, Project, Education, Certification):
            M.objects.all().delete()

        skills = {
            "Languages": ["Java", "Python", "C", "SQL"],
            "Backend": ["Spring Boot", "FastAPI", "REST APIs", "Microservices", "Spring Security", "JWT Authentication"],
            "Frontend": ["HTML", "CSS", "JavaScript", "React"],
            "Data & Tools": ["PostgreSQL", "SQLite", "MongoDB", "Git", "GitHub", "Linux", "VS Code", "Cloud deployment"],
        }
        n = 0
        for cat, names in skills.items():
            for name in names:
                Skill.objects.create(category=cat, name=name, order=n)
                n += 1

        Project.objects.create(
            order=1, title="AI-Powered Placement Preparation Platform",
            tagline="Interview prep, from resume to mock interview",
            bullets=(
                "Built an end-to-end interview preparation platform with an AI Resume Builder, Resume Analyzer and AI Interview Coaching.\n"
                "Developed a resume builder with guided ATS-friendly sections, live preview, saved-draft persistence and PDF/DOCX export."
            ),
            tech="Node.js, Express, MongoDB, JavaScript, HTML/CSS, Socket.io, jsPDF, html-to-docx",
            link="https://github.com/roddasasidhar5-cmyk",
        )
        Project.objects.create(
            order=2, title="AttendAI",
            tagline="Face recognition attendance system",
            bullets=(
                "Built an AI-powered attendance system using real-time face recognition with liveness detection, replacing manual roll calls.\n"
                "Developed a full-stack app with role-based access control, mobile camera support, bulk student upload and crash-resilient session recovery, reachable across a LAN over HTTPS."
            ),
            tech="Python, Flask, React, SQLite, OpenCV, dlib, Tailwind CSS",
            link="https://github.com/roddasasidhar5-cmyk",
        )

        Education.objects.create(order=1, degree="B.Tech, Computer Science & Engineering",
            institution="Geetanjali Institute of Science and Technology, Nellore", period="Expected Jan 2028", score="GPA 8.75")
        Education.objects.create(order=2, degree="Intermediate",
            institution="Viswasai Junior College, Nellore", period="Jan 2024", score="GPA 8.78")
        Education.objects.create(order=3, degree="Board of Secondary Education",
            institution="Sai Millennium School, Nellore", period="Jan 2022", score="GPA 9.14")

        Certification.objects.create(order=1, title="Web Development", issuer="Corizo", year="2025",
            description="HTML, CSS, JavaScript, responsive web design and full-stack fundamentals.")
        Certification.objects.create(order=2, title="Android App Development", issuer="Corizo", year="2025",
            description="Android applications using Java and Android Studio.")

        self.stdout.write(self.style.SUCCESS("Portfolio content loaded."))
