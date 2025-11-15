from django.db import models
from django.utils import timezone


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Clothes', 'Clothes'),
        ('Food', 'Food'),
        ('Services', 'Services'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    seller = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    stock = models.PositiveIntegerField(default=1)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    date_added = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-date_added']
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def __str__(self):
        return f"{self.name} ({self.category})"

    @property
    def image_url(self):
        """Return full image URL or empty string if no image."""
        try:
            if self.image and hasattr(self.image, 'url'):
                return self.image.url
        except ValueError:
            return ''
        return ''
