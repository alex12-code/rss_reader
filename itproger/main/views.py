from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import RegisterUserForm, AuthenticationForm


# Create your views here.
class RegisterUser(CreateView):
    form_class = RegisterUserForm
    template_name = "main/register.html"
    success_url = reverse_lazy("home")


class LoginUser(LoginView):
    form_class = AuthenticationForm
    template_name = "main/login.html"


def logout_user(request):
    logout(request)
    return redirect("home")


def index(request):
    return render(request, "main/index.html")


def about(request):
    return render(request, "main/about.html")
