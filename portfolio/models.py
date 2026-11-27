from django.db import models


class SiteProfile(models.Model):
    """Single row holding the text that is edited live on the page."""
    name = models.CharField(max_length=120)
    email = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    location = models.CharField(max_length=120)
    linkedin = models.CharField(max_length=250)
    github = models.CharField(max_length=250)
    summary = models.TextField()
    about = models.TextField()
    roles = models.TextField(help_text="Typing animation lines, one per line")

    @classmethod
    def load(cls):
        from django.conf import settings
        keys = ("name", "email", "phone", "location", "linkedin", "github", "summary", "about", "roles")
        obj, _ = cls.objects.get_or_create(pk=1, defaults={k: settings.PROFILE[k] for k in keys})
        return obj

    @property
    def roles_list(self):
        return [r.strip() for r in self.roles.splitlines() if r.strip()] or ["software"]

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.CharField(max_length=60)
    name = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.category}: {self.name}"


class Project(models.Model):
    title = models.CharField(max_length=120)
    tagline = models.CharField(max_length=160, blank=True)
    bullets = models.TextField(help_text="One bullet per line")
    tech = models.CharField(max_length=250, help_text="Comma separated")
    link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def bullet_list(self):
        return [b.strip() for b in self.bullets.splitlines() if b.strip()]

    def tech_list(self):
        return [t.strip() for t in self.tech.split(",") if t.strip()]

    def __str__(self):
        return self.title


class Education(models.Model):
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    period = models.CharField(max_length=60)
    score = models.CharField(max_length=40)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "education"

    def __str__(self):
        return self.degree


class Certification(models.Model):
    title = models.CharField(max_length=150)
    issuer = models.CharField(max_length=80)
    year = models.CharField(max_length=10)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField(max_length=2000)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} ({self.email})"
