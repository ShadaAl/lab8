from django import forms
from .models import Book
from .models import Student, Student2, UserProfile


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "price", "quantity", "pubdate", "rating", "publisher"]
        widgets = {
            "pubdate": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "address"]


class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ["name", "addresses"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["username", "profile_pic"]
