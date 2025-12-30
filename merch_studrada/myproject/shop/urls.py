from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('catalog/', views.catalog, name='catalog'),
    path('checkout/', views.checkout, name='checkout'),
]
