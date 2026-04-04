from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView,ListView,DetailView,CreateView
from django.urls import reverse_lazy
from django.core.paginator import Paginator

from .forms import *


# Create your views here.
class RegisterUser(CreateView):
    form_class = RegisterUserForm
    template_name = 'main/register.html'
    success_url = reverse_lazy('home')

class LoginUser(LoginView):
    form_class = AuthenticationForm
    template_name = 'main/login.html'

def logout_user(request):
    logout(request)
    return redirect('home')

def index(request):
    data ={
        'title': 'Главная страница!!',
        'values': ['Some', 'Hello', '123'],
        'obj' : {
        'car': 'bmw',
        'age': 18,
        'hobby': 'rap'
        }
    }
    return render(request,'main/index.html', data)

def about(request):
    return render(request,'main/about.html')
