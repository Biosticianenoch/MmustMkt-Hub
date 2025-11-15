from django.urls import path
from .views import (
    FeedbackListCreateView,
    ContactMessageCreateView,
    NewsletterSubscribeView
)

urlpatterns = [
    # 💬 Public Feedback: list all + submit new
    path("", FeedbackListCreateView.as_view(), name="feedback-list-create"),

    # 📞 Contact Form
    path("contact/", ContactMessageCreateView.as_view(), name="contact-create"),

    # 📰 Newsletter Subscription
    path("newsletter/subscribe/", NewsletterSubscribeView.as_view(), name="newsletter-subscribe"),
]
