from rest_framework import serializers
from .models import ContactSeller

class ContactSellerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSeller
        fields = '__all__'
