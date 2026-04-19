from django.shortcuts import render
from .models import Book
from django.db.models import Q, Count, Avg, Sum, Max, Min
from .models import Book, Student, Address
def simple_query(request):
    mybooks = Book.objects.all()
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks=books=Book.objects.filter(author__isnull = False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')

from django.shortcuts import render
from django.db.models import Q, Avg, Max, Min, Sum, Count
from .models import Book, Student

def task1(request):
    books = Book.objects.filter(price__lte=80)
    return render(request, 'books/task1.html', {'books': books})

def task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'books/task2.html', {'books': books})

def task3(request):
    books = Book.objects.filter(~Q(edition__gt=3) & ~Q(title__icontains='qu'))
    return render(request, 'books/task3.html', {'books': books})

def task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'books/task4.html', {'books': books})

def task5(request):
    stats = Book.objects.aggregate(
        total_count=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'books/task5.html', {'stats': stats})

def task7(request):
    cities = Student.objects.values('address__city').annotate(student_count=Count('id'))
    return render(request, 'books/task7.html', {'cities': cities})
