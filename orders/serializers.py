from rest_framework import serializers
from django.contrib.auth import get_user_model
from products.models import Product
from .models import Order, OrderItem

User = get_user_model()


# =====================================================
# 🧩 ORDER ITEM SERIALIZER
# =====================================================
class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source="product.name")
    seller_name = serializers.SerializerMethodField()  # ✅ safer for both User/text
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    class Meta:
        model = OrderItem
        fields = [
            "id",
            "product",
            "product_name",
            "seller",
            "seller_name",
            "price",
            "quantity",
        ]
        extra_kwargs = {
            "seller": {"required": False, "allow_null": True},
        }

    def get_seller_name(self, obj):
        """Return seller's username or fallback to product.seller text."""
        if obj.seller:
            return getattr(obj.seller, "username", str(obj.seller))
        # If the product itself has a plain-text seller field
        if hasattr(obj.product, "seller"):
            return str(obj.product.seller)
        return None


# =====================================================
# 🧾 ORDER SERIALIZER
# =====================================================
class OrderSerializer(serializers.ModelSerializer):
    buyer_username = serializers.ReadOnlyField(source="buyer.username")
    items = OrderItemSerializer(many=True, read_only=True)       # For GET
    items_data = OrderItemSerializer(many=True, write_only=True) # For POST

    class Meta:
        model = Order
        fields = [
            "id",
            "buyer_username",
            "buyer_name",
            "buyer_phone",
            "buyer_address",
            "payment_method",
            "delivery_option",
            "delivery_fee",
            "total_price",
            "status",
            "items_data",   # for POST
            "items",        # for GET
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "buyer_username",
            "created_at",
            "updated_at",
            "status",
        ]

    def create(self, validated_data):
        """
        ✅ Create an order linked to the authenticated buyer.
        Automatically assigns seller if it's a real User,
        ignores it if Product.seller is just a string.
        """
        request = self.context.get("request")
        buyer = request.user if request and request.user.is_authenticated else None

        items_data = validated_data.pop("items_data", [])
        order = Order.objects.create(buyer=buyer, **validated_data)

        for item_data in items_data:
            product = item_data["product"]

            # 🧠 Handle both cases safely:
            seller = getattr(product, "seller", None)
            if not isinstance(seller, User):
                seller = None  # avoids ValueError if it's a string like "Kanga"

            OrderItem.objects.create(
                order=order,
                product=product,
                seller=seller,
                price=item_data.get("price"),
                quantity=item_data.get("quantity", 1),
            )

        return order
