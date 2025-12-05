from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

# Главная страница
def home_view(request):
    return render(request, 'home.html')

urlpatterns = [
    path('', home_view, name='home'),                # Главная
    path('admin/', admin.site.urls),
   path('shop/', include('myShop.urls')),
]
