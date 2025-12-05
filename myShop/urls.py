from django.urls import path
from . import views

urlpatterns = [
    path('', views.shop_home, name='shop_home'),
    path('categories/', views.categories_view, name='categories'),
    path('products/', views.products_view, name='products'),
    path('categories/<int:cat_id>/', views.category_products_view, name='category_products'),
]
