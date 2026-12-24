from django.shortcuts import render

PRODUCTS = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "qty": 18, "price": 85000},
    {"id": 2, "name": "Mouse", "category": "Accessories", "qty": 4, "price": 800},
    {"id": 3, "name": "Desk Lamp", "category": "Office", "qty": 0, "price": 2400},
]
CATEGORIES = ["Electronics", "Accessories", "Office"]

def inventory_view(request):
    products = list(PRODUCTS)
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        category = request.POST.get("category", "").strip()
        qty = int(request.POST.get("qty", 0) or 0)
        price = int(request.POST.get("price", 0) or 0)
        if name and category:
            next_id = max((p["id"] for p in products), default=0) + 1
            products.append({"id": next_id, "name": name, "category": category, "qty": qty, "price": price})

    for p in products:
        if p["qty"] == 0:
            p["status"] = "Out of Stock"
            p["badge"] = "bg-danger"
        elif p["qty"] < 10:
            p["status"] = "Low Stock"
            p["badge"] = "bg-warning text-dark"
        else:
            p["status"] = "In Stock"
            p["badge"] = "bg-success"

    context = {
        "products": products,
        "categories": CATEGORIES,
        "total_count": len(products),
        "low_count": sum(1 for p in products if p["status"] == "Low Stock"),
        "out_count": sum(1 for p in products if p["status"] == "Out of Stock"),
    }
    return render(request, "inventory/inventory.html", context)