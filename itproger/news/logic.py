import os

import feedparser
from dateparser import parse
import pdfkit
from django.contrib.auth.models import User

from .models import Articles, MyFiles
from django.conf import settings

conf = pdfkit.configuration(wkhtmltopdf="C:\\Program Files\\wkhtmltopdf\\bin\\wkhtmltopdf.exe")


# "https://eadaily.com/ru/rss/index.xml" - всё норм работает
# https://tvzvezda.ru/export/rss.xml


def parsing(link: str, limit: int, user_id=None):
    article = Articles.objects.all()
    user = User.objects.get(id=user_id)
    data = feedparser.parse(link)
    news_list = []
    Articles.objects.filter(user_id=user).delete()# пока хз как без этого, потом поравлю нормально

    if len(data.entries) < limit:# проверка чтоб новостей не было меньше чем заданный лимит
        limit = len(data.entries)

    for element in range(limit):# парсим полученную страницу по колхозному и сохраням в бд
        news = {}
        news["title"] = data.entries[element].title
        for el in feedparser.parse(data.entries[element].link).feed.links:
            if el.get("rel") == "image_src":
                news["img_href"] = el.get("href")
        news["summary"] = data.entries[element].summary
        news["link"] = data.entries[element].link
        data_published = parse(data.entries[element].published)
        news["data"] = data_published.strftime("%d.%m.%Y %H:%M")
        news_list.append(news)
        #        article.user_id = User.username
        article = Articles(
            title=news["title"],
            full_text=news["summary"],
            img=news["img_href"],
            link=news["link"],
            date=data_published,
            user_id=user,
        )
        article.save()


def max_feed(link: str) -> int:
    data = feedparser.parse(link)
    max_len = len(data.entries)
    return max_len


def save_file(user_id=None, url=None):# как то тож колхоз через эту библиотеку, но пока так
    user = User.objects.get(id=user_id)
    my_files = MyFiles.objects.all()

    file = pdfkit.from_url(
        f"{url}",#теперь запашет на любом хосте
        f"media/uploads_model/output{user_id}.pdf",
        configuration=conf,
    )
    MyFiles.objects.filter(user_id=user).delete()
    my_files = MyFiles(file=f"uploads_model/output{user_id}.pdf", user_id=user)
    my_files.save()# сохраняем в бд
