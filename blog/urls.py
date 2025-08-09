from django.urls import path
from . import views
from blog.views import index

urlpatterns = [
    path('', views.index, name='index'),  # пример главной страницы приложения blog
    # здесь остальные пути вашего приложения
]