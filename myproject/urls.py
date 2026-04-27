
from django.contrib import admin
from django.urls import path
from apps.bookmodule import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path('books/simple/query/', views.simple_query),
    path('books/complex/query/', views.complex_query),
    path('admin/', admin.site.urls),
    path('books/lab9/task1', views.task1),
    path('books/lab9/task2', views.task2),
    path('books/lab9/task3', views.task3),
    path('books/lab9/task4', views.task4),
    path('books/lab9/task5', views.task5),
    path('books/lab9/task6', views.task6),
]

