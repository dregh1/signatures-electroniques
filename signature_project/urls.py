from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('register/')),   # Redirection de la racine vers /register/
    path('', include('authority.urls')),               # Inclus les routes de ton app "authority"
]
