from django.contrib.auth.models import AbstractUser
from django.db import models

# ==========================
# 🎭 Role Choices
# ==========================
ROLE_CHOICES = [
    ("buyer", "Buyer"),
    ("seller", "Seller"),
    ("delivery", "Delivery Partner"),
    ("admin", "Admin"),
]

# ==========================
# 👤 Custom User Model
# ==========================
class User(AbstractUser):
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="buyer")
    phone = models.CharField(max_length=20, blank=True, null=True)
    student_id = models.CharField(max_length=50, blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username


# ==========================
# 🏪 Seller Profile
# ==========================
class SellerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="seller_profile")
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=100)
    national_id = models.CharField(max_length=20)
    business_type = models.CharField(
        max_length=50,
        choices=[
            ("Retail", "Retail"),
            ("Wholesale", "Wholesale"),
            ("Service Provider", "Service Provider"),
            ("Manufacturer", "Manufacturer"),
            ("Other", "Other"),
        ],
    )

    def __str__(self):
        return f"{self.full_name} ({self.user.username})"


# ==========================
# 🪪 Verification Model
# ==========================
class Verification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="verifications")
    student_email = models.EmailField()
    id_card_image = models.ImageField(upload_to="verifications/")
    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
        ],
        default="pending",
    )
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Verification for {self.user.username} ({self.status})"


# ==========================
# 🛍️ Buyer Profile
# ==========================
class BuyerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="buyer_profile")
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=100)
    id_number = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.user.username})"
