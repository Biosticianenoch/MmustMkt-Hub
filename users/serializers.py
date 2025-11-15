from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import get_user_model
from .models import Verification, SellerProfile, BuyerProfile

User = get_user_model()


# -----------------------------------------
# 🔐 Register Serializer
# -----------------------------------------
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password]
    )

    class Meta:
        model = User
        fields = ("username", "email", "password", "role", "phone", "student_id")

    def create(self, validated_data):
        """Create a new user account and hash the password."""
        user = User.objects.create(
            username=validated_data["username"],
            email=validated_data.get("email"),
            role=validated_data.get("role", "buyer"),
            phone=validated_data.get("phone"),
            student_id=validated_data.get("student_id"),
        )
        user.set_password(validated_data["password"])
        user.save()
        return user


# -----------------------------------------
# 👤 User Serializer
# -----------------------------------------
class UserSerializer(serializers.ModelSerializer):
    """Serializer for viewing and managing users"""

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "role",
            "phone",
            "student_id",
            "is_verified",
        )


# -----------------------------------------
# 🏪 Seller Profile Serializer
# -----------------------------------------
class SellerProfileSerializer(serializers.ModelSerializer):
    """Handles seller profile data for the dashboard"""

    class Meta:
        model = SellerProfile
        fields = [
            "id",
            "full_name",
            "email",
            "phone",
            "location",
            "national_id",
            "business_type",
        ]


# -----------------------------------------
# 🎓 Verification Serializer
# -----------------------------------------
class VerificationSerializer(serializers.ModelSerializer):
    """Handles student or seller verification process"""

    class Meta:
        model = Verification
        exclude = ("user",)
        read_only_fields = ("status", "submitted_at")


# 🛍️ Buyer Profile Serializer
# -----------------------------------------
class BuyerProfileSerializer(serializers.ModelSerializer):
    """Handles buyer profile data (used in buyer dashboard)"""

    class Meta:
        model = BuyerProfile
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "location",
            "id_number",
        ]

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        # Create token as usual
        token = super().get_token(user)
        # Add custom claims
        token['role'] = user.role
        return token

    def validate(self, attrs):
        # Normal validation (checks username/password)
        data = super().validate(attrs)
        # Add extra response data (role, username, etc.)
        data['role'] = self.user.role
        data['username'] = self.user.username
        return data

