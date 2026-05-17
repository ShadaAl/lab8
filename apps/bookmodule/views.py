from django.shortcuts import render
from .models import Book
from django.db.models import Q, Count, Avg, Sum, Max, Min
from .models import Book, Student, Address
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone


def simple_query(request):
    mybooks = Book.objects.all()
    return render(request, "bookmodule/bookList.html", {"books": mybooks})


def complex_query(request):
    mybooks = books = (
        Book.objects.filter(author__isnull=False)
        .filter(title__icontains="and")
        .filter(edition__gte=2)
        .exclude(price__lte=100)[:10]
    )
    if len(mybooks) >= 1:
        return render(request, "bookmodule/bookList.html", {"books": mybooks})
    else:
        return render(request, "bookmodule/index.html")


from django.shortcuts import render
from django.db.models import Q, Avg, Max, Min, Sum, Count
from .models import Book, Student

"""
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
"""
from django.shortcuts import render
from django.db.models import (
    Sum,
    Avg,
    Max,
    Min,
    Count,
    Q,
    F,
    ExpressionWrapper,
    FloatField,
)
from .models import Book, Publisher


def task1(request):
    total_stock = Book.objects.aggregate(total=Sum("quantity"))["total"] or 1
    books = Book.objects.annotate(
        availability_percentage=ExpressionWrapper(
            (F("quantity") * 100.0) / total_stock, output_field=FloatField()
        )
    )
    return render(request, "books/lab9/task1.html", {"books": books})


def task2(request):
    publishers = Publisher.objects.annotate(total_book_stock=Sum("book__quantity"))
    return render(request, "books/lab9/task2.html", {"publishers": publishers})


def task3(request):
    publishers = Publisher.objects.annotate(oldest_book=Min("book__pubdate"))
    return render(request, "books/lab9/task3.html", {"publishers": publishers})


def task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg("book__price"),
        min_price=Min("book__price"),
        max_price=Max("book__price"),
    )
    return render(request, "books/lab9/task4.html", {"publishers": publishers})


def task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count("book", filter=Q(book__rating__gt=3))
    )
    return render(request, "books/lab9/task5.html", {"publishers": publishers})


def task6(request):
    publishers = Publisher.objects.annotate(
        filtered_count=Count(
            "book",
            filter=Q(book__price__gt=50, book__quantity__gte=1, book__quantity__lt=5),
        )
    )
    return render(request, "books/lab9/task6.html", {"publishers": publishers})


# lab9_part1


def list_books_p1(request):
    books = Book.objects.all()
    return render(request, "books/lab9_part1/listbooks.html", {"books": books})


def add_book_p1(request):
    if request.method == "POST":
        t = request.POST.get("title")
        p = request.POST.get("price")
        q = request.POST.get("quantity")

        Book.objects.create(title=t, price=p, quantity=q, pubdate=timezone.now())
        return redirect("list_books_p1")
    return render(
        request, "books/lab9_part1/addbook.html", {"books": Book.objects.all()}
    )


def edit_book_p1(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == "POST":
        book.title = request.POST.get("title")
        book.price = request.POST.get("price")
        book.quantity = request.POST.get("quantity")
        book.save()
        return redirect("list_books_p1")
    return render(request, "books/lab9_part1/editbook.html", {"book": book})


def delete_book_p1(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect("list_books_p1")


from .forms import BookForm


# lab9_part2
def list_books_p2(request):
    books = Book.objects.all()
    return render(request, "books/lab9_part2/listbooks.html", {"books": books})


def add_book_p2(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():  # التحقق من صحة البيانات تلقائياً
            form.save()
            return redirect("list_books_p2")
    else:
        form = BookForm()
    return render(request, "books/lab9_part2/addbook.html", {"form": form})


def edit_book_p2(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect("list_books_p2")
    return render(
        request, "books/lab9_part2/editbook.html", {"form": form, "book": book}
    )


def delete_book_p2(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect("list_books_p2")


# (Many-to-Many)
def add_student_m2m(request):
    form = Student2Form(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("list_students_m2m")
    return render(request, "books/lab11/add_student_m2m.html", {"form": form})


# رفع الصور
def upload_profile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)  # request.FILES ضرورية للصور
        if form.is_valid():
            form.save()
            return redirect("list_profiles")
    else:
        form = ProfileForm()
    return render(request, "books/lab11/upload_profile.html", {"form": form})
