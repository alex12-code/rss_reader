from django.db import models

# Create your models here.
class Articles(models.Model):
    title = models.CharField("название статьи", max_length=250)
    anons = models.CharField('анонс', max_length=250)
    full_text = models.TextField('Статья')
    date = models.DateTimeField('Дата публикации')

    def __str__(self):
        return f' Носвость: {self.title}'


    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"


class MyFiles(models.Model):
    file = models.FileField(upload_to="uploads_model")