from django.contrib import admin
from .models import Company, Application


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "created_at")
    search_fields = ("name",)


admin.site.register(Application)