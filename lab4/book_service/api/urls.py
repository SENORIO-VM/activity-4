from django.urls import path
from .views import manage_books, book_detail

urlpatterns = [
    path('books', manage_books),           # Handles all books & adding
    path('books/<str:book_id>', book_detail), # Handles specific book operations
]