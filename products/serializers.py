from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'category',
            'description',
            'price',
            'seller',
            'location',
            'stock',
            'image',
            'image_url',
            'date_added',
        ]

    def get_image_url(self, obj):
        """Return full absolute image URL for frontend access."""
        request = self.context.get('request')
        try:
            if obj.image and hasattr(obj.image, 'url'):
                if request:
                    return request.build_absolute_uri(obj.image.url)
                return obj.image.url
        except ValueError:
            return ''
        return ''
