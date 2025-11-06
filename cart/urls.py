from django.urls import path
from . import views

urlpatterns = [
    path('cart/', views.cart_list_create, name='cart-list-create'),
    path('cart/<int:pk>/', views.cart_detail, name='cart-detail'),
]
