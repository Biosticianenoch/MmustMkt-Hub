from django.urls import path
from . import views

urlpatterns = [
    # 🔹 Step 1: Initialize a payment
    path("init/", views.initialize_payment, name="paystack-init"),

    # 🔹 Step 2: Paystack callback/webhook (for charge.success events)
    path("callback/", views.paystack_callback, name="paystack-callback"),

    # 🔹 Step 3: Verify a transaction manually (optional frontend call)
    path("verify/<str:reference>/", views.verify_transaction, name="paystack-verify"),
]
