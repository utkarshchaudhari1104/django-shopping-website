# shop/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Product
from django.contrib.auth import logout
from django.http import HttpResponse

def get_products():
    return [
        {"id": 1, "name": "Iphone 16 Pro Max", "price": 150000, "img": "shop/images/iphone.jpg", "desc": "powerful performance and stunning camera in your hands .Sleek design, lightning-fast, and built for the future."},
        {"id": 2, "name": "Asus G-16 Strix", "price": 175000, "img": "shop/images/strix.jpg", "desc": "high-performance gaming laptop with stunning graphics .Powerful, fast, and built for an immersive gaming experience."},
        {"id": 3, "name": "Skull Candy", "price": 7999, "img": "shop/images/skull.jpg", "desc": "bold sound with deep bass and stylish design .Comfortable, durable, and perfect for music on the go."},
        {"id": 4, "name": "Samsung Galaxy S25 Ultra", "price": 125000, "img": "shop/images/ultra.jpg", "desc": "sleek design with powerful performance and advanced features .Experience smooth multitasking and stunning visuals like never before."},
        {"id": 5, "name": "Google Pixel 9 Pro", "price": 100000, "img": "shop/images/google.jpg", "desc": "capture every moment with its advanced camera and AI features .Smooth performance and sleek design for a next-level smartphone experience."},
        {"id": 6, "name": "Samsung Galaxy Z Fold 7", "price": 160000, "img": "shop/images/fold.jpg", "desc": "innovative foldable design with a large, immersive display .Powerful performance and versatile functionality for work and play."},
        {"id": 7, "name": "LG Microwave", "price": 18000, "img": "shop/images/oven.jpg", "desc": "This oven delivers even cooking and perfect results every time .Efficient, reliable, and ideal for all your baking and roasting needs."},
        {"id": 8, "name": "Philips Air Fryer", "price": 10000, "img": "shop/images/air.jpg", "desc": "Healthy frying with little to no oil for crispy, delicious meals .Fast, easy, and perfect for guilt-free indulgence."},
        {"id": 9, "name": "Vaccum Cleaner", "price": 11000, "img": "shop/images/vaccum.jpg", "desc": "Powerful suction and advanced filtration for a cleaner home .Lightweight, easy to use, and perfect for all floor types."},
        {"id": 10, "name": "LG Fridge", "price": 30000, "img": "shop/images/fridge.png", "desc": "spacious and energy-efficient, keeping your food fresh longer .Stylish design with smart storage for all your cooling needs."},
        {"id": 11, "name": "Washing Machine", "price": 25000, "img": "shop/images/washing.png", "desc": "Make laundry effortless with this high-performance washing machine, delivering spotless clothes every time.Designed for convenience and efficiency, it saves you time while caring for all types of fabrics."},
        {"id": 12, "name": "LG Fridge", "price": 20000, "img": "shop/images/machine.jpg", "desc": "cleans clothes efficiently with powerful wash cycles .Easy to use, durable, and perfect for everyday laundry needs."},
        {"id": 13, "name": "LG Fridge", "price": 1000, "img": "shop/images/kettle.jpg", "desc": "boils water quickly and safely for your daily needs .Sleek, convenient, and perfect for tea, coffee, or instant drinks."},
        {"id": 14, "name": "LG Fridge", "price": 1000, "img": "shop/images/boiler.jpg", "desc": "perfectly cooks eggs in minutes with minimal effort .Safe, fast, and convenient for your daily breakfast needs."},
        {"id": 15, "name": "LG Fridge", "price": 3000, "img": "shop/images/mixer.jpg", "desc": "effortlessly blends, grinds, and mixes ingredients for perfect results .Powerful, versatile, and ideal for everyday cooking."},
        {"id": 16, "name": "LG Fridge", "price": 3000, "img": "shop/images/juicer.jpg", "desc": "extracts fresh, healthy juice quickly and effortlessly .Efficient, easy to use, and perfect for a nutritious start to your day."},
    ]

def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")  # Already logged in, redirect to home
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "shop/Login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


@login_required(login_url="/login/")
def home(request):
    products = get_products()
    return render(request, "shop/home.html", {"products": products})

@login_required(login_url="/login/")
def about(request):
    return render(request, "shop/about.html")

@login_required(login_url="/login/")
def contact(request):
    return render(request, "shop/contact.html")

def search(request):
    query = request.GET.get("q", "").strip()
    products = get_products()
    results = []
    if query:
        results = [p for p in products if query.lower() in p["name"].lower()]
    return render(request, "shop/search.html", {"query": query, "results": results})

def add_to_cart(request, product_id):
    products = {p["id"]: p for p in get_products()}
    product = products.get(product_id)
    if not product:
        return redirect("home")  # Product not found, redirect or show error
    cart = request.session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    request.session["cart"] = cart
    return redirect("cart")

def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session["cart"] = cart
    return redirect("cart")

@login_required(login_url="/login/")
def cart(request):
    products = {p["id"]: p for p in get_products()}
    cart_session = request.session.get("cart", {})
    cart_items = []
    total = 0
    for pid_str, qty in cart_session.items():
        pid = int(pid_str)
        prod = products.get(pid)
        if not prod:
            continue
        subtotal = prod["price"] * qty
        total += subtotal
        cart_items.append({
            "id": pid,
            "name": prod["name"],
            "price": prod["price"],
            "qty": qty,
            "subtotal": subtotal,
        })
    return render(request, "shop/cart.html", {"cart_items": cart_items, "total": total})

@login_required(login_url="/login/")
def product_detail(request, product_id):
    products = get_products()
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return HttpResponse("Product not found.", status=404)
    return render(request, "shop/product_detail.html", {"product": product})