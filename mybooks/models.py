from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)   # اسم الكتاب
    author = models.CharField(max_length=100)  # المؤلف
    published_date = models.DateField()        # تاريخ النشر
    isbn = models.CharField(max_length=13, unique=True)  # رقم ISBN
    pages = models.IntegerField()              # عدد الصفحات
    language = models.CharField(max_length=30) # اللغة

    def __str__(self):
        return self.title
