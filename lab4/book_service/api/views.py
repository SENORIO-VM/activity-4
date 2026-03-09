from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Your existing in-memory database
books_db = [
    {"id": "1", "title": "Clean Code", "author": "Robert C. Martin", "price": 499.00},
    {"id": "2", "title": "Introduction to Algorithms", "author": "Thomas H. Cormen", "price": 899.00}
]

@csrf_exempt
def manage_books(request):
    # 1. GET ALL BOOKS
    if request.method == 'GET':
        return JsonResponse(books_db, safe=False, status=200)

    # 2. ADD A BOOK (Create)
    elif request.method == 'POST':
        new_book = json.loads(request.body)
        books_db.append(new_book)
        return JsonResponse(new_book, status=201)

@csrf_exempt
def book_detail(request, book_id):
    # Find the book in our list
    book = next((b for b in books_db if b["id"] == str(book_id)), None)
    
    if not book:
        return JsonResponse({"error": "Book not found"}, status=404)

    # 3. GET BOOK BY ID
    if request.method == 'GET':
        return JsonResponse(book, status=200)

    # 4. UPDATE BOOK
    elif request.method == 'PUT':
        update_data = json.loads(request.body)
        book.update(update_data)
        return JsonResponse(book, status=200)

    # 5. DELETE BOOK
    elif request.method == 'DELETE':
        books_db.remove(book)
        return HttpResponse(status=204)