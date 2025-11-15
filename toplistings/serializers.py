from rest_framework import serializers
from .models import TopListing

class TopListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = TopListing
        fields = '__all__'
