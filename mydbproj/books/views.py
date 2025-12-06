from django.shortcuts import render
from .models import Book

def hello_world(request):
    #return render("Hello, World with MySQL!")
    return render(request, 'hello.html', {'message': 'Hello, World with MySQL!'})

def list_books(request):
    books = Book.objects.all()
    return render(request, "list_books.html", {"book": books})


