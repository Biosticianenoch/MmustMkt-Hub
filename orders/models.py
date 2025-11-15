from django.db import models
from django.utils import timezone
from products.models import Product
from django.contrib.auth import get_user_model

User = get_user_model()


class Order(models.Model):
    """🧾 Represents a customer order placed on the marketplace."""

    PAYMENT_CHOICES = [
        ("Cash on Delivery", "Cash on Delivery"),
        ("M-PESA", "M-PESA"),
    ]

    DELIVERY_CHOICES = [
        ("Pickup at Campus", "Pickup at Campus (Free)"),
        ("Within MMUST", "Within MMUST (KES 50)"),
        ("Kakamega Town", "Kakamega Town (KES 100)"),
    ]

    # 👤 Linked authenticated buyer
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")

    # 🧍 Buyer details
    buyer_name = models.CharField(max_length=100)
    buyer_phone = models.CharField(max_length=20)
    buyer_address = models.CharField(max_length=255)

    # 💳 Payment & Delivery
    payment_method = models.CharField(max_length=50, choices=PAYMENT_CHOICES)
    delivery_option = models.CharField(max_length=50, choices=DELIVERY_CHOICES)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # 💰 Order total
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    # ⏰ Tracking
    status = models.CharField(max_length=50, default="Pending")
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)  # ✅ Auto-updates each save

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.id} - {self.buyer_name}"


class OrderItem(models.Model):
    """🧩 Represents a single product item within an order."""

    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    seller = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"

    @property
    def total(self):
        """Returns total price for this item."""
        return self.price * self.quantity
