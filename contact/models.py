from django.db import models

class ContactSeller(models.Model):
    seller_name = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message to {self.seller_name}"
