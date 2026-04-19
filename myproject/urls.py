
from django.contrib import admin
from django.urls import path
from apps.bookmodule import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path('books/simple/query/', views.simple_query),
    path('books/complex/query/', views.complex_query),
]
urlpatterns = [
    path('books/task1', views.task1, name='task1'),
    path('books/task2', views.task2, name='task2'),
    path('books/task3', views.task3, name='task3'),
    path('books/task4', views.task4, name='task4'),
    path('books/task5', views.task5, name='task5'),
    path('books/task7', views.task7, name='task7'),
]
