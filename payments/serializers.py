# payments/serializers.py
from rest_framework import serializers
from .models import PaystackTransaction

class PaystackTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaystackTransaction
        fields = [
            "id",
            "reference",
            "transaction_id",
            "status",
            "message",
            "amount",
            "currency",
            "authorization_code",
            "email",
            "phone_number",
            "full_name",
            "channel",
            "provider",
            "paid_at",
            "created_at",
            "updated_at",
            "raw_response",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "raw_response"]
