from django.shortcuts import render

def main_page(request):
    return render(request, 'main.html')

def profile(request):
    return render(request, 'profile.html')

def register(request):
    return render(request, 'register.html')

def login(request):
    return render(request, 'login.html')

def catalog(request):
    return render(request, 'catalog.html')

def checkout(request):
    return render(request, 'checkout.html')



from django.shortcuts import render, get_object_or_404
from .models import Product

def product_detail(request, product_id):
    # Отримуємо товар за ID або видаємо помилку 404, якщо не знайдено
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})

from django.shortcuts import render
from .models import Product  # Імпортуємо модель

def index(request):
    products = Product.objects.all()  # Беремо всі товари з бази
    return render(request, 'catalog.html', {'products': products})

from django.shortcuts import render
from .models import Product #

def catalog(request):
    # Цей рядок витягує всі товари з бази
    products = Product.objects.all() 
    # Ми передаємо список 'products' у ваш HTML
    return render(request, 'catalog.html', {'products': products})