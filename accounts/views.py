from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth import authenticate

from accounts.forms import EmailLoginForm, ProfileUpdateForm, RegisterForm


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()

        user = authenticate(
        request,
        email=user.email,
        password=form.cleaned_data["password1"],
        )

        if user is not None:
            user.is_staff=True
            login(request, user)

            messages.success(request, "Welcome! Your account has been created.")
            return redirect("accounts:profile")
    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    form = EmailLoginForm(request, request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        if not form.cleaned_data.get("remember_me"):
            request.session.set_expiry(0)
        messages.success(request, "You are signed in.")
        return redirect(request.GET.get("next") or "accounts:profile")
    return render(request, "accounts/login.html", {"form": form})


@login_required
def profile_view(request):
    form = ProfileUpdateForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("accounts:profile")
    return render(request, "accounts/profile.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("core:home")
