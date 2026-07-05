from django.urls import path
from .views import home ,book_list,create_book

urlpatterns = [
    path('home', home),
    path('book-list', book_list),
    path('book-create', create_book)
]