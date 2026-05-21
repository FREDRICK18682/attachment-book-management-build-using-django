from django.db import models

# Create your models here.

class Book(models.Model):
    book_id = models.CharField(max_length=20)
    book_title = models.CharField(max_length=100)
    book_author = models.CharField(max_length=100)
    def  _str_(self):
        return self.book_title