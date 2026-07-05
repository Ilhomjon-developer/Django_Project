from django.shortcuts import render
from .models import Book
from django.http import HttpResponse
# Create your views here.

def home(request):
    return render(request, 'index.html')

def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', context={'books':  books})


def create_book(request):
    if request.method == "POST":
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        janr = request.POST.get('janr')
        author = request.POST.get('author')
        Book.objects.create(title=title, desc=desc, price=price, quantity=quantity, janr=janr, author=author)

    return render(request, 'book_create.html')