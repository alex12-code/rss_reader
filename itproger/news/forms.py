from argparse import Action
from .models import *
from django import forms
from django.forms import ModelChoiceField
from django.core.files import File

class UserForm(forms.Form):
    data = forms.CharField(max_length=200)
    limit = forms.IntegerField(required=False)


class UserFormSort(forms.Form):
    sort = forms.CharField(max_length=200)
    data = forms.DateTimeField()

GEEKS_CHOICES = (
        ("1", "Сначала старые"),
        ("2", "Сначало новые"),
    )
class DataSelectForm(forms.Form):
    data_select = forms.ChoiceField(choices=GEEKS_CHOICES)


SAVE_CHOICES = (
        ("1", "pdf"),
        ("2", "fb2"),
    )

class FileSveForm(forms.Form):
    save_choices = forms.ChoiceField(choices=SAVE_CHOICES)


class UploadFileForm(forms.Form):
    file = forms.FileField(label='file')
