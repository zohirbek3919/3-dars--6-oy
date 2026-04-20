from django.shortcuts import render
from .models import Category, News


def home(request):
    categories = Category.objects.all()
    news_list = News.objects.filter(published=True).order_by('-id')

    return render(request, 'main/index.html', {
        'categories': categories,
        'news_list': news_list
    })


def news_category(request, category_id):
    categories = Category.objects.all()
    news_list = News.objects.filter(
        category_id=category_id,
        published=True
    ).order_by('-id')

    return render(request, 'main/index.html', {
        'categories': categories,
        'news_list': news_list
    })


def news_detail(request, id):
    categories = Category.objects.all()
    news = News.objects.filter(id=id, published=True).first()

    return render(request, 'main/detail.html', {
        'categories': categories,
        'news': news
    })