from django.contrib import admin
from .models import Order, OrderItem


# ================================
# 🧾 Inline Items (Order Items)
# ================================
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ("product", "seller", "price", "quantity", "subtotal")
    readonly_fields = ("seller", "subtotal")

    # ✅ Automatically calculate subtotal
    def subtotal(self, obj):
        return f"KES {obj.price * obj.quantity:,.2f}" if obj.price and obj.quantity else "-"
    subtotal.short_description = "Subtotal"


# ================================
# 🧾 Order Admin Configuration
# ================================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "buyer_name",
        "buyer_phone",
        "buyer_address",
        "payment_method",
        "delivery_option",
        "delivery_fee",
        "total_price",
        "status",
        "created_at",
    )
    list_display_links = ("id", "buyer_name")
    search_fields = ("buyer_name", "buyer_phone", "buyer_address")
    list_filter = ("status", "payment_method", "delivery_option", "created_at")
    ordering = ("-created_at",)

    readonly_fields = ("created_at", "updated_at")
    inlines = [OrderItemInline]

    fieldsets = (
        ("🧍 Buyer Information", {
            "fields": ("buyer_name", "buyer_phone", "buyer_address")
        }),
        ("💳 Payment & Delivery", {
            "fields": ("payment_method", "delivery_option", "delivery_fee")
        }),
        ("💰 Order Summary", {
            "fields": ("total_price", "status", "created_at", "updated_at")
        }),
    )


# ================================
# 📦 Order Item Admin (optional)
# ================================
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order",
        "product",
        "seller",
        "price",
        "quantity",
        "get_subtotal",
    )
    search_fields = ("product__name", "order__buyer_name", "seller__username")
    list_filter = ("seller",)

    def get_subtotal(self, obj):
        return f"KES {obj.price * obj.quantity:,.2f}" if obj.price and obj.quantity else "-"
    get_subtotal.short_description = "Subtotal"
