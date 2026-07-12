import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import db

# --- Customer APIs ---

@csrf_exempt
@require_http_methods(["POST"])
def add_customer_view(request):
    try:
        data = json.loads(request.body)
        cust_id = db.add_customer(data)
        return JsonResponse({"message": "Customer added successfully", "customer_id": cust_id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_customers_view(request):
    try:
        customers = db.get_customers()
        return JsonResponse(customers, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
@require_http_methods(["PUT"])
def update_customer_view(request, id):
    try:
        data = json.loads(request.body)
        updated = db.update_customer(id, data)
        if updated:
            return JsonResponse({"message": f"Customer {id} updated successfully"}, status=200)
        return JsonResponse({"message": f"Customer {id} not found or no changes made"}, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_customer_view(request, id):
    try:
        deleted = db.delete_customer(id)
        if deleted:
            return JsonResponse({"message": f"Customer {id} deleted successfully"}, status=200)
        return JsonResponse({"error": f"Customer {id} not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# --- Category APIs ---

@csrf_exempt
@require_http_methods(["POST"])
def add_category_view(request):
    try:
        data = json.loads(request.body)
        cat_id = db.add_category(data)
        return JsonResponse({"message": "Category added successfully", "category_id": cat_id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_categories_view(request):
    try:
        categories = db.get_categories()
        return JsonResponse(categories, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
@require_http_methods(["PUT"])
def update_category_view(request, id):
    try:
        data = json.loads(request.body)
        updated = db.update_category(id, data)
        if updated:
            return JsonResponse({"message": f"Category {id} updated successfully"}, status=200)
        return JsonResponse({"message": f"Category {id} not found or no changes made"}, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_category_view(request, id):
    try:
        deleted = db.delete_category(id)
        if deleted:
            return JsonResponse({"message": f"Category {id} deleted successfully"}, status=200)
        return JsonResponse({"error": f"Category {id} not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# --- Product APIs ---

@csrf_exempt
@require_http_methods(["POST"])
def add_product_view(request):
    try:
        data = json.loads(request.body)
        prod_id = db.add_product(data)
        return JsonResponse({"message": "Product added successfully", "product_id": prod_id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_products_view(request):
    try:
        products = db.get_products()
        return JsonResponse(products, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
@require_http_methods(["PUT"])
def update_product_view(request, id):
    try:
        data = json.loads(request.body)
        updated = db.update_product(id, data)
        if updated:
            return JsonResponse({"message": f"Product {id} updated successfully"}, status=200)
        return JsonResponse({"message": f"Product {id} not found or no changes made"}, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_product_view(request, id):
    try:
        deleted = db.delete_product(id)
        if deleted:
            return JsonResponse({"message": f"Product {id} deleted successfully"}, status=200)
        return JsonResponse({"error": f"Product {id} not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# --- Cart APIs ---

@csrf_exempt
@require_http_methods(["POST"])
def add_cart_item_view(request):
    try:
        data = json.loads(request.body)
        cart_id = db.add_cart_item(data)
        return JsonResponse({"message": "Product added to cart successfully", "cart_id": cart_id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_cart_view(request):
    try:
        cart_items = db.get_cart_items()
        return JsonResponse(cart_items, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
@require_http_methods(["PUT"])
def update_cart_item_view(request, id):
    try:
        data = json.loads(request.body)
        updated = db.update_cart_item(id, data)
        if updated:
            return JsonResponse({"message": f"Cart item {id} updated successfully"}, status=200)
        return JsonResponse({"message": f"Cart item {id} not found or no changes made"}, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_cart_item_view(request, id):
    try:
        deleted = db.delete_cart_item(id)
        if deleted:
            return JsonResponse({"message": f"Cart item {id} deleted successfully"}, status=200)
        return JsonResponse({"error": f"Cart item {id} not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# --- Order APIs ---

@csrf_exempt
@require_http_methods(["POST"])
def add_order_view(request):
    try:
        data = json.loads(request.body)
        order_id = db.add_order(data)
        return JsonResponse({"message": "Order placed successfully", "order_id": order_id}, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["GET"])
def get_orders_view(request):
    try:
        orders = db.get_orders()
        return JsonResponse(orders, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
@require_http_methods(["PUT"])
def update_order_view(request, id):
    try:
        data = json.loads(request.body)
        updated = db.update_order(id, data)
        if updated:
            return JsonResponse({"message": f"Order {id} updated successfully"}, status=200)
        return JsonResponse({"message": f"Order {id} not found or no changes made"}, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_order_view(request, id):
    try:
        deleted = db.delete_order(id)
        if deleted:
            return JsonResponse({"message": f"Order {id} deleted successfully"}, status=200)
        return JsonResponse({"error": f"Order {id} not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
