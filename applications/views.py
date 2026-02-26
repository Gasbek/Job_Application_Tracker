from django.shortcuts import render
from django.contrib.auth.decorators import login_required 


def home(request):
    return render(request, "home.html")
@login_required
def appliscation_list(request):
    return render(request, "applications/applications_list.html")

@login_required
def companies_list(request):
    return render(request, "applications/companies_list.html")

@login_required
def followups(request):
    return render(request, "applications/followups.html")

