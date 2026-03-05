from django.contrib import admin
from .models import Company, Application


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "created_at")
    search_fields = ("name",)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "company", "position", "status", "applied_date", "next_followup_date", "created_at")
    list_filter = ("status", "company")
    search_fields = ("company__name", "position", "source", "user__username")
    ordering = ("-created_at",)