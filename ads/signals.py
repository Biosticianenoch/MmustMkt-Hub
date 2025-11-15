# ads/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Ad
from feedbacks.models import NewsletterSubscriber

@receiver(post_save, sender=Ad)
def send_new_ad_email(sender, instance, created, **kwargs):
    if created:
        subject = f"New Ad: {instance.title}"
        message = (
            f"Hi there!\n\n"
            f"Check out our latest ad: {instance.title}\n\n"
            f"{instance.description}\n\n"
            f"Don't miss this opportunity!\n\n"
            f"Best regards,\n"
            f"MMUST MarketHub Team 🚀"
        )
        # List of all subscriber emails
        recipient_list = [subscriber.email for subscriber in NewsletterSubscriber.objects.all()]
        if recipient_list:
            send_mail(subject, message, None, recipient_list)
