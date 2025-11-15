# products/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Product
from feedbacks.models import NewsletterSubscriber

@receiver(post_save, sender=Product)
def send_new_product_email(sender, instance, created, **kwargs):
    if created:
        subject = f"New Product Alert: {instance.name}"
        message = (
            f"Hi there!\n\n"
            f"We have a new product: {instance.name}\n\n"
            f"{instance.description}\n\n"
            f"Check it out now on MarketHub!\n\n"
            f"Best regards,\n"
            f"MMUST MarketHub Team 🚀"
        )
        recipient_list = [subscriber.email for subscriber in NewsletterSubscriber.objects.all()]
        if recipient_list:
            send_mail(subject, message, None, recipient_list)
