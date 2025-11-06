# # payments/views.py
# import razorpay
# from django.conf import settings
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Payment
# from .serializers import PaymentSerializer
# from orders.models import Order

# @api_view(['POST'])
# def create_payment(request):
#     try:
#         order_id = request.data.get('order_id')
#         order = Order.objects.get(id=order_id)

#         client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

#         amount = int(order.total_price * 100)  # Razorpay amount in paise
#         razorpay_order = client.order.create({
#             'amount': amount,
#             'currency': 'INR',
#             'payment_capture': 1
#         })

#         payment = Payment.objects.create(
#             order=order,
#             payment_id=razorpay_order['id'],
#             amount=order.total_price
#         )

#         serializer = PaymentSerializer(payment)
#         return Response({
#             "razorpay_order_id": razorpay_order['id'],
#             "razorpay_key": settings.RAZORPAY_KEY_ID,
#             "amount": amount,
#             "currency": "INR",
#             "payment": serializer.data
#         }, status=status.HTTP_201_CREATED)

#     except Exception as e:
#         return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
