from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User

class Author(models.Model):
    name = models.CharField(max_length=100)
    is_famous = models.BooleanField(default=False)


    class Meta:
        db_table = "authors"

    def __str__(self):
        return self.name

class Quote(models.Model):
    text = models.TextField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='quotes_written')
    date_added = models.PositiveBigIntegerField(null=True)
    is_featured = models.BooleanField(default=False)

    class Meta: 
        db_table = 'quotes'

    def __str__(self):
        return self.text

