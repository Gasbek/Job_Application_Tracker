from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required 
from .models import Company 
from .forms import CompanyForm


#основная станица
def home(request):
    return render(request, "home.html")
@login_required
def appliscation_list(request):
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
    
    
    
