from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

class Company(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE, related_name="companies")
    name = models.CharField(max_length=255)
    website = models.URLField(blank=True)
    location = models.CharField(max_length=255, blank = True)
    notes = models.TextField(blank=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    


class Application(models.Model):

    user = models.ForeignKey(User, on_delete = models.CASCADE)
    
    STATUS_APPLIED = "applied"
    STATUS_INTERVIEW = "interview"
    STATUS_OFFER = "offer"
    STATUS_REJECTED = "rejected"

    STATUS_CHOICES = [
        (STATUS_APPLIED, "Applied"),
        (STATUS_INTERVIEW, "Interview"),
        (STATUS_OFFER, "Offer"),
        (STATUS_REJECTED, "Rejected"),
    ]


    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="applications",
        null=True,
    )

    position = models.CharField(max_length=255)

    status = models.CharField(
        max_length=20,
        choices= STATUS_CHOICES, 
        default= STATUS_APPLIED,

    )

    salary_range = models.CharField(max_length=255, blank=True)
    source = models.CharField(max_length=255, blank=True)
    applied_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    last_contact_date = models.DateField(null=True, blank=True)
    next_followup_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
    
    def __str__(self):
        return (f"{self.company.name} - {self.position}")