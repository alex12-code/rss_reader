from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from .models import MyFiles, Articles
from .forms import UserForm
from .logic import max_feed, parsing, save_file


# Create your views here.
def news_home(request):
    data = ""
    news = {}
    form = UserForm(request.POST or None)
    if form.is_valid():
        data = form.cleaned_data.get("data")
        if request.POST["limit"] == "" or int(request.POST["limit"]) > max_feed(data):
            limit = max_feed(data)
        else:
            limit = int(request.POST["limit"])
        news = parsing(data, limit, request.user.id)

        path_to_view = reverse('save_news',args=[request.user.id])
        full_url = request.build_absolute_uri(path_to_view) # получаем url страницы на которой сохраняем новости

        save_file(request.user.id,full_url)

        return redirect("your_news", request.user.id)

    context = {"form": form, "data": data, "news": news}
    return render(request, "news/news_home.html", context)


def your_news(request, user_id):# просто вывод ваших новостей
    user = get_object_or_404(User, id=user_id)
    user_article = Articles.objects.filter(user_id=user)
    user_file = MyFiles.objects.filter(user_id=user)

    context = {"user_article": user_article, "user_file": user_file, "user": user}
    return render(request, "news/your_news.html", context)


def save_news(request, user_id):# короче такая же страница как и ваши нвоости, только без левой панели, чтоб по кайфу в пдф было сохранять, хотел течез json делать но забил хуй если честно
    user = get_object_or_404(User, id=user_id)
    user_article = Articles.objects.filter(user_id=user)
    user_file = MyFiles.objects.filter(user_id=user)

    context = {"user_article": user_article, "user_file": user_file, "user": user}
    return render(request, "news/save_news_pdf.html", context)
