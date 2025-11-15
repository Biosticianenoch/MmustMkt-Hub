from django.contrib import admin
from django.utils.html import format_html
from .models import PaystackTransaction
from django.conf import settings

PAYSTACK_DASHBOARD_URL = "https://dashboard.paystack.com/transaction/"  # base URL

@admin.register(PaystackTransaction)
class PaystackTransactionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "reference_link",
        "email",
        "phone_number",
        "amount",
        "currency",
        "status",
        "channel",
        "provider",
        "paid_at",
        "created_at",
    )
    search_fields = (
        "reference",
        "email",
        "phone_number",
        "authorization_code",
        "transaction_id",
    )
    list_filter = ("status", "channel", "provider", "created_at")
    ordering = ("-created_at",)
    readonly_fields = (
        "reference",
        "transaction_id",
        "email",
        "phone_number",
        "amount",
        "currency",
        "channel",
        "provider",
        "authorization_code",
        "status",
        "paid_at",
        "created_at",
        "updated_at",
        "raw_response",
    )

    fieldsets = (
        ("Transaction Info", {
            "fields": (
                "reference",
                "transaction_id",
                "status",
                "amount",
                "currency",
                "paid_at",
            ),
        }),
        ("Customer Details", {
            "fields": (
                "email",
                "phone_number",
                "full_name",
            ),
        }),
        ("Payment Channel", {
            "fields": (
                "channel",
                "provider",
                "authorization_code",
            ),
        }),
        ("System Data", {
            "fields": (
                "created_at",
                "updated_at",
                "raw_response",
            ),
        }),
    )

    # -----------------------------
    # Make reference clickable
    # -----------------------------
    def reference_link(self, obj):
        url = f"{PAYSTACK_DASHBOARD_URL}{obj.reference}"
        return format_html('<a href="{}" target="_blank">{}</a>', url, obj.reference)

    reference_link.short_description = "Reference"
