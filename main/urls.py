from django.urls import path
from .views import home, news_detail, news_category

urlpatterns = [
    path('', home, name='home'),
    path('category/<int:category_id>/', news_category, name='news_category'),
    path('news/<int:id>/', news_detail, name='news_detail'),
]