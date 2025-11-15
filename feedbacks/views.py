from rest_framework import generics, permissions
from .models import Feedback, ContactMessage, NewsletterSubscriber
from .serializers import FeedbackSerializer, ContactMessageSerializer, NewsletterSubscriberSerializer
import requests
from django.conf import settings
from django.core.mail import send_mail
import logging

WEB3FORMS_URL = "https://api.web3forms.com/submit"

logger = logging.getLogger(__name__)


def send_email(subject: str, message: str, from_name: str, from_email: str):
    """
    Send an email via Django and Web3Forms.
    """
    # 1️⃣ Django Email
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            ["mmustmkthub@gmail.com"],
            fail_silently=False,
        )
    except Exception as e:
        logger.error("⚠️ Django email send failed: %s", e)

    # 2️⃣ Web3Forms Email
    payload = {
        "access_key": getattr(settings, "WEB3FORMS_ACCESS_KEY", ""),
        "subject": subject,
        "from_name": from_name,
        "from_email": from_email or "noreply@mmustmarkethub.com",
        "message": message,
        "to": "mmustmkthub@gmail.com",
    }
    try:
        requests.post(WEB3FORMS_URL, json=payload, timeout=10)
    except requests.RequestException as e:
        logger.error("⚠️ Web3Forms email failed: %s", e)


# 💬 Feedback View
class FeedbackListCreateView(generics.ListCreateAPIView):
    queryset = Feedback.objects.all().order_by("-created_at")
    serializer_class = FeedbackSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        feedback = serializer.save()
        subject = f"🌟 New Feedback from {feedback.name} ({feedback.rating}/5)"
        message = (
            f"Name: {feedback.name}\n"
            f"Email: {feedback.email}\n"
            f"Rating: {feedback.rating}/5\n\n"
            f"Message:\n{feedback.message}"
        )
        send_email(subject, message, feedback.name, feedback.email)


# 📞 Contact Message View
class ContactMessageCreateView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        contact = serializer.save()
        subject = f"📩 New Contact Message: {contact.subject}"
        message = (
            f"Name: {contact.name}\n"
            f"Email: {contact.email}\n\n"
            f"Message:\n{contact.message}"
        )
        send_email(subject, message, contact.name, contact.email)


# 📰 Newsletter Subscribe View
class NewsletterSubscribeView(generics.CreateAPIView):
    queryset = NewsletterSubscriber.objects.all()
    serializer_class = NewsletterSubscriberSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        subscriber = serializer.save()
        # Optional: send a welcome email
        subject = "📰 Subscription Confirmed"
        message = f"Hello {subscriber.email},\n\nThank you for subscribing to our newsletter!"
        send_email(subject, message, "MMUST MarketHub", subscriber.email)
