from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class Articles(models.Model):
    title = models.CharField("название статьи", max_length=250)
    img = models.ImageField(upload_to="img")
    full_text = models.TextField("Статья")
    link = models.CharField("ссылка на статью", max_length=250)
    date = models.DateTimeField("Дата публикации")
    user_id = models.ForeignKey(User, on_delete=models.PROTECT)

    def __str__(self):
        return f" Носвость: {self.title}"

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"


class MyFiles(models.Model):
    file = models.FileField(upload_to="uploads_model")
    user_id = models.ForeignKey(User, on_delete=models.PROTECT)
