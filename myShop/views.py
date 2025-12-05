from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def shop_home(request):
    return render(request, 'myShop/home.html')

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'myShop/categories.html', {'categories': categories})

def products_view(request):
    products = Product.objects.select_related('category').all()
    return render(request, 'myShop/products.html', {'products': products})

def category_products_view(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    products = category.products.all()
    return render(request, 'myShop/category_products.html', {'category': category, 'products': products})

