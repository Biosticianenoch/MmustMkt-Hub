from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer


# ===============================
# 🛒 Create New Order (Buyer)
# ===============================
class OrderCreateView(generics.CreateAPIView):
    """
    POST /api/orders/
    Used by buyers to place a new order.
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_serializer_context(self):
        # Pass request to serializer for automatic buyer linking
        return {"request": self.request}


# ===============================
# 📦 View My Orders (Authenticated Buyer)
# ===============================
class MyOrdersView(generics.ListAPIView):
    """
    GET /api/orders/mine/
    Returns all orders made by the authenticated user.
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(buyer=self.request.user).order_by("-created_at")


# ===============================
# 🚚 Track Single Order by ID
# ===============================
class TrackOrderView(APIView):
    """
    GET /api/orders/track/<id>/
    Returns order details and current status.
    """
    permission_classes = [permissions.AllowAny]

    def get(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
            serializer = OrderSerializer(order, context={"request": request})
            return Response(serializer.data)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=status.HTTP_404_NOT_FOUND)


# ===============================
# 🧾 Seller Orders List
# ===============================
class SellerOrdersView(generics.ListAPIView):
    """
    GET /api/orders/seller/?seller_id=<id>
    Returns all orders that include products sold by a given seller.
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        seller_id = self.request.query_params.get("seller_id")
        if not seller_id:
            return Order.objects.none()

        # Get distinct orders that contain products sold by the given seller
        return (
            Order.objects.filter(items__seller_id=seller_id)
            .prefetch_related("items__product", "items__seller")
            .order_by("-created_at")
            .distinct()
        )

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        data = []

        for order in queryset:
            for item in order.items.all():
                if str(item.seller_id) == self.request.query_params.get("seller_id"):
                    data.append({
                        "order_id": order.id,
                        "buyer_name": order.buyer_name,
                        "buyer_phone": order.buyer_phone,
                        "buyer_address": order.buyer_address,
                        "payment_method": order.payment_method,
                        "delivery_option": order.delivery_option,
                        "status": order.status,
                        "total_price": order.total_price,
                        "created_at": order.created_at,
                        "product_name": item.product.name,
                        "price": item.price,
                        "quantity": item.quantity,
                    })

        return Response(data)


# ===============================
# 🔍 Authenticated Buyer Search Orders by Name
# ===============================
class AuthenticatedOrderSearchView(APIView):
    """
    GET /api/orders/search/?buyer_name=Enoch
    Allows authenticated buyers to search their own orders by buyer_name.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        buyer_name = request.query_params.get("buyer_name", "").strip()

        if not buyer_name:
            return Response(
                {"error": "Please provide a buyer name."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Limit search to the authenticated buyer’s own orders
        orders = Order.objects.filter(
            buyer=request.user,
            buyer_name__icontains=buyer_name
        ).order_by("-created_at")

        if not orders.exists():
            return Response(
                {"message": "No orders found for this name."},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OrderSerializer(orders, many=True, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)
