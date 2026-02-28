from django.db import models
from django.conf import settings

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
    STATUS_CHOICES = [
        ("applied", "Applied"),
        ("interview","Interview"),
        ("offer","Offer"),
        ("rejected","Rejected"),

    ]
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="applications")
    position = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="applied")
    applied_date = models.DateField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.position} at {self.company}"