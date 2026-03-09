import requests
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

orders_db = []

@csrf_exempt
def manage_orders(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        book_id = data.get("bookId")
        try:
            # Service Communication: Requesting book data from Port 8000
            response = requests.get('http://127.0.0.1:8000/books')
            books = response.json()
            if any(str(b['id']) == str(book_id) for b in books):
                orders_db.append(data)
                return JsonResponse({"message": "Order created successfully", "order": data}, status=201)
            return JsonResponse({"error": "Book not found"}, status=404)
        except:
            return JsonResponse({"error": "Book Service is down"}, status=503)
    elif request.method == 'GET':
        return JsonResponse(orders_db, safe=False, status=200)