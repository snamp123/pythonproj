
from django.contrib import admin
from django.urls import path
from .views import hello_world
from .views import list_books
from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', hello_world, name='hello'),
    path("books/", views.list_books, name="list_books"),

]
