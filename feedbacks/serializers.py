from rest_framework import serializers
from .models import Feedback, ContactMessage, NewsletterSubscriber

# 💬 Feedback Serializer
class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = "__all__"
        read_only_fields = ["created_at"]  # timestamp readonly

# 📞 Contact Message Serializer
class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = "__all__"

# 📰 Newsletter Subscriber Serializer
class NewsletterSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsletterSubscriber
        fields = "__all__"
