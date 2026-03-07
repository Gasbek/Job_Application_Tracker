from django import forms 
from .models import Company, Application

class CompanyForm(forms.ModelForm):
    class Meta: 
        model = Company
        fields = ['name','website','notes']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            "company",
            "position",
            "status",
            "salary_range",
            "source",
            "applied_date",
            "notes",
            "last_contact_date",
            "next_followup_date",
        ]
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields["company"].queryset = Company.objects.filter(user=user)
            


