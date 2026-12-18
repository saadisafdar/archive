from django.http import Http404, HttpResponse

PRODUCTS = {
    1: {"name": "Laptop", "price": 85000},
    2: {"name": "Mouse", "price": 800},
}

def product_page(request, product_id):
    product = PRODUCTS.get(product_id)
    if not product:
        raise Http404("Product not found")
    return HttpResponse(f"{product['name']} costs Rs. {product['price']}")