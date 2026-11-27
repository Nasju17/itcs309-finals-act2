"""
Views = the Python code that runs when someone opens a page.
"""
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from .forms import LoginForm, RegisterForm


def home(request):
    """Display the welcome page."""
    if request.user.is_authenticated:
        return redirect("dashboard")

    return render(request, "accounts/welcome.html")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect("login")
        messages.error(request, "Please fix the errors below and try again.")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    next_url = request.POST.get("next") or request.GET.get("next") or ""

    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():                
            login(request, form.get_user()) 

            if form.cleaned_data.get("remember_me"):
                request.session.set_expiry(settings.SESSION_COOKIE_AGE) 
            else:
                request.session.set_expiry(0) 

            if next_url and url_has_allowed_host_and_scheme(
                next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
            ):
                return redirect(next_url)
            return redirect("dashboard")
    else:
        form = LoginForm(request)
        if next_url:
            messages.info(request, "Please log in to continue.")

    return render(request, "accounts/login.html", {"form": form, "next": next_url})


@require_POST
def logout_view(request):
    """Logging out must be a POST (a button), so other sites cannot log you out."""
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")


@never_cache        
@login_required      
def dashboard_view(request):
    return render(request, "accounts/dashboard.html")