from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from feedbacks.models import NewsletterSubscriber

@receiver(post_save, sender=NewsletterSubscriber)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        subject = "Welcome to Mmust Market Hub Newsletter!"
        message = (
            f"Hi there!\n\n"
            f"Thank you for subscribing to Mmust Market Hub Newsletter.\n"
            f"You'll now receive the latest updates and offers.\n\n"
            f"Best regards,\n"
            f"MMUST MarketHub Team 🚀"
        )
        recipient_list = [instance.email]
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,  # use your configured from email
            recipient_list,
            fail_silently=False
        )
