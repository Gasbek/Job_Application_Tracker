from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required 
from django.core.paginator import Paginator

from .models import Company, Application
from .forms import CompanyForm, ApplicationForm
from django.contrib import messages

#основная станица
def home(request):
    return render(request, "home.html")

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
            messages.success(request, "Company created successfully.")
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
            messages.success(request, "Company updated successfully.")
            return redirect ("applications:company_list")
        
    else:
        form = CompanyForm(instance=company)
    
    return render(request, "applications/company_form.html", {"form": form})


@login_required 
def company_delete(request, pk):
    company = get_object_or_404(Company, pk=pk, user=request.user)

    if request.method == "POST":
        company.delete()
        messages.success(request, "Company deleted successfully.")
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
    
    status = request.GET.get("status")
    if status:
        applications = applications.filter(status = status)

    paginator = Paginator(applications, 5) 
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    
    context = {
        "applications" : applications,
        "selected_status" : status,
        "page_obj": page_obj,
    }
    
    return render(request, "applications/application_list.html", context)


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
            messages.success(request, "Application created succesfully")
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
            messages.success(request, "Application updates succesfully")
            return redirect("applications:application_list")
    else:
        form = ApplicationForm(instance=application, user=request.user)

    return render(request, "applications/application_form.html", {"form": form})


@login_required
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)

    if request.method == "POST":
        application.delete()
        messages.success(request, "Application deleted successfully")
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

@login_required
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
        messages.success(request, f"Status changed to {status} successfully")

    return redirect("applications:pipeline")



from django.utils import timezone
@login_required
def followups(request):
    today = timezone.now().date()

    overdue = Application.objects.filter(
        user=request.user, 
        next_followup_date__lt = today
    ).order_by("next_followup_date")
    
    today_apps = Application.objects.filter(
        user=request.user,
        next_followup_date = today
    )

    upcoming = Application.objects.filter(
        user=request.user,
        next_followup_date__gt = today
    )

    return render(
        request,
        "applications/followups.html",
        {
            "overdue": overdue,
            "today_apps": today_apps,
            "upcoming": upcoming,
        },
    )

@login_required
def mark_followed_up(request, pk):
    app = get_object_or_404(Application,pk=pk,user=request.user)

    if request.method == "POST":
        
        app.next_followup_date = None 
        app.save()
        messages.success(request, "Followup marked as completed")
    return redirect("applications:followups")

@login_required 
def delete_followup(request, pk):
    app = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == "POST":
        app.next_followup_date = None 
        
    
   




    
