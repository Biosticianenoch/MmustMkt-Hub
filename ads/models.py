from django.db import models

class Ad(models.Model):
    TARGET_CHOICES = [
        ("Students", "Students"),
        ("Staff", "Staff"),
        ("General Public", "General Public"),
        ("Local Businesses", "Local Businesses"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="ads/", blank=True, null=True)
    target_audience = models.CharField(max_length=100, choices=TARGET_CHOICES)
    duration_days = models.PositiveIntegerField(default=7)
    budget_kes = models.DecimalField(max_digits=10, decimal_places=2, default=1000.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
