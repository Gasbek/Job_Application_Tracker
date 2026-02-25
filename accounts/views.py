from django.shortcuts import render, redirect 
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

from . forms import RegisterForm, LoginForm 

def redirect_after_login(request, default = "/applications/"):
#after login will return User back to the page he was on 
    next_url = request.GET.get("next") or request.POST.get("next")
    return redirect(next_url or default)

@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.user.is_authenticated:
        return redirect("/applications/")  # было /application/ (ошибка)

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect_after_login(request)  # редирект только при успехе
        # если невалидно — падаем вниз и рендерим форму с ошибками
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})

@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("/applications/")

    form = LoginForm(request, data=request.POST or None) 

    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect_after_login(request)
    return render(request, "accounts/login.html", {"form": form})
    
@login_required
def logout_view(request):
    logout(request)
    return redirect('/')

    




