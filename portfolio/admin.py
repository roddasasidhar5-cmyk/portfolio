from django.contrib import admin
from .models import SiteProfile, Skill, Project, Education, Certification, ContactMessage

admin.site.register([SiteProfile, Skill, Project, Education, Certification])


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created")
    readonly_fields = ("name", "email", "message", "created")
