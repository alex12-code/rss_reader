from django.urls import path
from . import views


urlpatterns = [
    path('', views.news_home, name = 'news_home'),
    path('your_news', views.your_news, name = 'your_news'),
    path('save_news', views.save_news, name='save_news')
]