from argparse import Action

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from .models import *
from django import forms
from django.forms import ModelChoiceField
from django.core.files import File



class RegisterUserForm(UserCreationForm):

    username = forms.CharField(label ="Логин", widget = forms.TextInput(attrs={'class':'form-input'}))
    password1 = forms.CharField(label ="Пароль", widget = forms.TextInput(attrs={'class':'form-input'}))
    password2 = forms.CharField(label ="Повторите пароль", widget = forms.TextInput(attrs={'class':'form-input'}))

    class Meta:
        model = User
        fields = ('username', 'password1','password1')
        widgets = {
            'username':forms.TextInput(attrs={'class':'form-input'}),
        'password1':forms.PasswordInput(attrs={'class':'form-input'}),
        'password2':forms.PasswordInput(attrs={'class':'form-input'})

        }


class LoginUserForm(AuthenticationForm):
    username = forms.CharField(label ="Логин", widget = forms.TextInput(attrs={'class':'form-input'}))
    password = forms.CharField(label ="Пароль", widget = forms.TextInput(attrs={'class':'form-input'}))