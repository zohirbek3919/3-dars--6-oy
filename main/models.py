from django.db import models
from datetime import datetime


def current_year():
    return datetime.now().year


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"Pk: {self.pk}. name:{self.name}"


class News(models.Model):
    author = models.CharField(max_length=255)
    text = models.TextField(blank=True, null=True)
    published_year = models.PositiveSmallIntegerField(default=current_year)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.author
    
    def __repr__(self):
        return f"Pk: {self.pk}. author:{self.author}"