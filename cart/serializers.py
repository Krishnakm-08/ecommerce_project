from rest_framework import serializers
from .models import Cart
from product.serializers import ProductSerializer  # To show product details inside cart

class CartSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'user', 'product', 'quantity', 'total_price', 'added_at']
        read_only_fields = ['user', 'total_price', 'added_at']
