from django.urls import path
from . import views

urlpatterns = [
    path('order/', views.order_list_create, name='order-list-create'),
    path('order/<int:pk>/', views.order_detail, name='order-detail'),
]
