from django.urls import path

from .views import home, new_detail


urlpatterns = [
    path('', home, name='home'),
    path('news/<int:news_id>/', new_detail, name='detail'),
]