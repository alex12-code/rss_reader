from django.shortcuts import render, redirect
from .models import *
from .forms import *
from .logica import *
import json

import logging


# Create your views here.
def news_home(request):
    data = ''
    news = {}
    form = UserForm(request.POST or None)
    fp = MyFiles.objects.all()
    if form.is_valid():
        data = form.cleaned_data.get("data")
        if request.POST['limit'] == '' or int(request.POST['limit']) > max_feed(data):
            limit = max_feed(data)
        else:
            limit = int(request.POST['limit'])
        news = parsing(data, limit)

        with open("data.json", "w") as f:
            json.dump(news, fp=f, indent=4)
            fp = MyFiles.objects.all().delete()
            fp = MyFiles(file='uploads_model/output.pdf')
            fp.save()
        return redirect('your_news')

    context = {'form': form, 'data': data,
               'news': news
               }

    return render(request, 'news/news_home.html', context)


def your_news(request):
    all_files = MyFiles.objects.all()
    data = ''
    form = DataSelectForm(request.POST or None)

    if form.is_valid():
        data = request.POST['data_select']

    news = data_sort(data)



    context = {'news': news, 'data': data,
               'form': form,'all_files':all_files,
               }

    return render(request, 'news/your_news.html', context)


def save_news(request):
    with open("data.json", "r") as f:
        news = json.load(f)
    context = {
               'news': news
               }
    return render(request, 'news/save_news_pdf.html',context)


