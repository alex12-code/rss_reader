from django.urls import path
from . import views

urlpatterns = [
    path("", views.news_home, name="news_home"),
    path("your_news/<int:user_id>/", views.your_news, name="your_news"),# добавил чтоб айди было, по кайфу
    path("save_news/<int:user_id>/", views.save_news, name="save_news"),
]
