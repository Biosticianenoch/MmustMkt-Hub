from rest_framework import serializers
from .models import Ad

class AdSerializer(serializers.ModelSerializer):
    target_audience_display = serializers.CharField(source='get_target_audience_display', read_only=True)

    class Meta:
        model = Ad
        fields = [
            "id",
            "title",
            "description",
            "image",
            "target_audience",
            "target_audience_display",
            "duration_days",
            "budget_kes",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]
