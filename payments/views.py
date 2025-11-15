# payments/views.py
import json
import requests
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from .models import PaystackTransaction
from .serializers import PaystackTransactionSerializer

# -------------------------------
# Paystack Config
# -------------------------------
PAYSTACK_SECRET_KEY = getattr(settings, "PAYSTACK_SECRET_KEY", "")
PAYSTACK_BASE_URL = "https://api.paystack.co"


# -------------------------------
# Step 1: Initialize Payment
# -------------------------------
@csrf_exempt
def initialize_payment(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "POST request required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        data = json.loads(request.body)
        email = data.get("email")
        amount = float(data.get("amount", 0))
        channel = data.get("channel", "card")

        if not email or amount <= 0:
            return JsonResponse(
                {"error": "Email and valid amount are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        payload = {
            "email": email,
            "amount": int(amount * 100),  # Paystack expects kobo
            "currency": "KES",
            "channels": ["card", "mobile_money", "bank"],
            "callback_url": request.build_absolute_uri("/api/payments/callback/"),
        }

        headers = {
            "Authorization": f"Bearer {PAYSTACK_SECRET_KEY}",
            "Content-Type": "application/json",
        }

        response = requests.post(
            f"{PAYSTACK_BASE_URL}/transaction/initialize",
            json=payload,
            headers=headers
        )
        res_data = response.json()

        if not res_data.get("status"):
            return JsonResponse(
                {"error": res_data.get("message", "Failed to initialize payment")},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Save transaction locally
        transaction = PaystackTransaction.objects.create(
            reference=res_data["data"]["reference"],
            amount=amount,
            email=email,
            channel=channel,
            status="pending",
            raw_response=res_data,
        )
        serializer = PaystackTransactionSerializer(transaction)

        return JsonResponse({
            "authorization_url": res_data["data"]["authorization_url"],
            "reference": res_data["data"]["reference"],
            "transaction": serializer.data,
        })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# -------------------------------
# Step 2: Paystack Callback / Webhook
# -------------------------------
@csrf_exempt
def paystack_callback(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
        event = data.get("event")

        if event != "charge.success":
            return JsonResponse({"status": "ignored"})

        tx_data = data.get("data", {})
        reference = tx_data.get("reference")

        # Verify payment
        headers = {"Authorization": f"Bearer {PAYSTACK_SECRET_KEY}"}
        verify_resp = requests.get(
            f"{PAYSTACK_BASE_URL}/transaction/verify/{reference}", headers=headers
        )
        verify_data = verify_resp.json()

        if not verify_data.get("status"):
            return JsonResponse(
                {"error": "Verification failed"},
                status=status.HTTP_400_BAD_REQUEST
            )

        verified = verify_data["data"]
        amount = verified["amount"] / 100
        email = verified["customer"]["email"]
        status_tx = verified["status"]

        transaction, _ = PaystackTransaction.objects.update_or_create(
            reference=reference,
            defaults={
                "transaction_id": verified.get("id"),
                "amount": amount,
                "status": status_tx,
                "email": email,
                "paid_at": verified.get("paid_at"),
                "raw_response": verify_data,
            }
        )
        serializer = PaystackTransactionSerializer(transaction)

        return JsonResponse({"status": "success", "transaction": serializer.data})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# -------------------------------
# Step 3: Manual Verify Endpoint
# -------------------------------
@csrf_exempt
def verify_transaction(request, reference):
    try:
        headers = {"Authorization": f"Bearer {PAYSTACK_SECRET_KEY}"}
        verify_resp = requests.get(
            f"{PAYSTACK_BASE_URL}/transaction/verify/{reference}", headers=headers
        )
        verify_data = verify_resp.json()

        if not verify_data.get("status"):
            return JsonResponse(
                {"error": "Verification failed"},
                status=status.HTTP_400_BAD_REQUEST
            )

        verified = verify_data["data"]

        transaction, _ = PaystackTransaction.objects.update_or_create(
            reference=reference,
            defaults={
                "transaction_id": verified.get("id"),
                "status": verified.get("status"),
                "amount": verified.get("amount", 0) / 100,
                "paid_at": verified.get("paid_at"),
                "raw_response": verify_data,
            }
        )
        serializer = PaystackTransactionSerializer(transaction)

        return JsonResponse({"transaction": serializer.data})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
