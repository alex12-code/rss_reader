import requests
import feedparser
import json
from dateparser import parse
import pdfkit
from tkinter import *
from tkinter import filedialog


conf = pdfkit.configuration(wkhtmltopdf="C:\\Program Files\\wkhtmltopdf\\bin\\wkhtmltopdf.exe")




# "https://eadaily.com/ru/rss/index.xml" - всё норм работает
#	https://tvzvezda.ru/export/rss.xml

def parsing(link:str, limit: int) ->list[dict]:
    data = feedparser.parse(link)
    news_list=[]
    for element in range(limit):
        news={}
        news['title'] = data.entries[element].title
        for el in feedparser.parse(data.entries[element].link).feed.links:
            if el.get('rel') == 'image_src':
                news['img_href'] = el.get('href')
        news['summary'] = data.entries[element].summary
        news['link'] = data.entries[element].link
        data_published = parse(data.entries[element].published)
        news['data'] = data_published.strftime("%d.%m.%Y %H:%M")
        news_list.append(news)
    with open("data.json", "w") as f:
        json.dump(news_list, fp=f, indent=4)
    save_file()
    return news_list



def max_feed(link: str) -> int:
    data = feedparser.parse(link)
    max_len = len(data.entries)
    return max_len


def data_sort(data:str) -> list[dict]:
    if data == '1':
        with open("data.json", "r") as f:
            news = json.load(f)
            news.reverse()
    else:
        with open("data.json", "r") as f:
            news = json.load(f)
    return news

def save_file():
    file = pdfkit.from_url('http://127.0.0.1:8000/news/save_news', f"media/uploads_model/output.pdf", configuration=conf)
    return file


def user_save_file():

    file = filedialog.asksaveasfile(initialfile='output.pdf',
                                    filetypes=[("Pdf file", ".pdf"),
                                               ("F2b file" , ".f2b"),
                                               ("Html file", ".html"),
                                               ("All files", ".*")
    ])

def handle_uploaded_file(f):
    with open(f"uploads/{f.name}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)