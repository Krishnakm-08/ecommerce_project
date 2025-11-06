from django.urls import path
from . import views

urlpatterns = [
    path('product/', views.product_list_create, name='product_list_create'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
]
