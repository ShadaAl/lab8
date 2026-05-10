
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
    path('books/lab9_part1/listbooks', views.list_books_p1, name='list_books_p1'),
    path('books/lab9_part1/addbook', views.add_book_p1, name='add_book_p1'),
    path('books/lab9_part1/editbook/<int:id>', views.edit_book_p1, name='edit_book_p1'),
    path('books/lab9_part1/deletebook/<int:id>', views.delete_book_p1, name='delete_book_p1'),
    path('books/lab9_part2/listbooks', views.list_books_p2, name='list_books_p2'),
    path('books/lab9_part2/addbook', views.add_book_p2, name='add_book_p2'),
    path('books/lab9_part2/editbook/<int:id>', views.edit_book_p2, name='edit_book_p2'),
    path('books/lab9_part2/deletebook/<int:id>', views.delete_book_p2, name='delete_book_p2'),
]

