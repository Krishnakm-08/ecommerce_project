from django.urls import path
from . import views

urlpatterns = [
    path('category/', views.category_list_create, name='category-list-create'),
    path('category/<int:pk>/', views.category_detail, name='category-detail'),
]
