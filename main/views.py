from django.shortcuts import render
from .models import Category, News


def home(request):
    context = {
        'categories': Category.objects.all(),
        'news': News.objects.all()
    }
    return render(request, 'main/index.html', context)


def new_detail(request, news_id):
    news = News.objects.get(id=news_id)
    return render(request, 'main/detail.html', {'news': news})