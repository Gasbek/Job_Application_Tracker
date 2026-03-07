from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required 

from .models import Company, Application
from .forms import CompanyForm, ApplicationForm

#основная станица
def home(request):
    return render(request, "home.html")
@login_required
def application_list(request):
    return render(request, "applications/applications_list.html")

@login_required
def followups(request):
    return render(request, "applications/followups.html")






#компании
@login_required
def company_list(request): 
    companies = Company.objects.filter(user=request.user)
    return render(request, "applications/company_list.html", {"companies": companies})


@login_required
def company_create(request):
    if request.method == "POST":
        form = CompanyForm(request.POST)
        if form.is_valid():
            company = form.save(commit=False)
            company.user = request.user
            company.save()
            return redirect("applications:company_list")   
    else:
        form = CompanyForm()
    return render(request, "applications/company_form.html", {"form":form}) 


@login_required
def company_update(request, pk):
    company = get_object_or_404(Company, pk=pk, user = request.user)

    if request.method == "POST":
        form = CompanyForm(request.POST, instance = company)
        if form.is_valid():
            form.save()
            return redirect ("applications:company_list")
        
    else:
        form = CompanyForm(instance=company)
    
    return render(request, "applications/company_form.html", {"form": form})


@login_required 
def company_delete(request, pk):
    company = get_object_or_404(Company, pk=pk, user=request.user)

    if request.method == "POST":
        company.delete()
        return redirect ("applications:company_list")
    return render(request, "applications/company_confirm_delete.html",{"company":company})
    


# Application
@login_required
def application_list(request):
    applications = (
        Application.objects
        .filter(user=request.user)
        .select_related("company")
        .order_by("-created_at")
    )
    return render(request, "applications/application_list.html", {"applications": applications})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    return render(request, "applications/application_detail.html", {"application": application})


@login_required
def application_create(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST, user=request.user)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            return redirect("applications:application_list")
    else:
        form = ApplicationForm(user=request.user)

    return render(request, "applications/application_form.html", {"form": form})


@login_required
def application_update(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)

    if request.method == "POST":
        form = ApplicationForm(request.POST, instance=application, user=request.user)
        if form.is_valid():
            form.save()
            return redirect("applications:application_list")
    else:
        form = ApplicationForm(instance=application, user=request.user)

    return render(request, "applications/application_form.html", {"form": form})


@login_required
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)

    if request.method == "POST":
        application.delete()
        return redirect("applications:application_list")

    return render(
        request,
        "applications/application_confirm_delete.html",
        {"application": application},
    )
    
@login_required
def pipeline(request): 
    applied = Application.objects.filter(
        user = request.user, 
        status = Application.STATUS_APPLIED
    )

    interview = Application.objects.filter(
        user = request.user,
        status = Application.STATUS_INTERVIEW
    )

    offer = Application.objects.filter(
        user = request.user,
        status = Application.STATUS_OFFER
    )

    rejected = Application.objects.filter(
        user = request.user, 
        status = Application.STATUS_REJECTED
    )

    context = {
        "applied" : applied,
        "interview" : interview, 
        "offer" : offer, 
        "rejected" : rejected,
    }

    return render(request, "applications/pipeline.hmtl", {"context" : context})

def change_status(request, pk, status):
    application = get_object_or_404(
        Application,
        pk=pk,
        user=request.user
    )

    allowed_statuses = [
        Application.STATUS_APPLIED,
        Application.STATUS_INTERVIEW,
        Application.STATUS_OFFER,
        Application.STATUS_REJECTED,
    ]

    if status in allowed_statuses:
        application.status = status
        application.save()

    return redirect("applications:pipeline")




    
