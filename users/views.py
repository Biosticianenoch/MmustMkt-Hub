from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password
from django.core.mail import send_mail

from .serializers import (
    RegisterSerializer,
    UserSerializer,
    VerificationSerializer,
    SellerProfileSerializer,
    BuyerProfileSerializer,
)
from .models import Verification, SellerProfile, BuyerProfile

User = get_user_model()


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("-date_joined")
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    # ---------- Register ----------
    @action(detail=False, methods=["post"], permission_classes=[permissions.AllowAny])
    def register(self, request):
        """Register new users"""
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

    # ---------- Verify ----------
    @action(detail=False, methods=["post"], url_path="verify")
    def verify(self, request):
        """Submit verification details"""
        serializer = VerificationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(
            {"message": "Verification submitted and pending approval."},
            status=status.HTTP_201_CREATED,
        )

    # ---------- Change Password ----------
    @action(detail=False, methods=["post"], url_path="change-password")
    def change_password(self, request):
        """Change current user's password"""
        old_pw = request.data.get("old_password")
        new_pw = request.data.get("new_password")

        if not check_password(old_pw, request.user.password):
            return Response({"error": "Old password incorrect."}, status=status.HTTP_400_BAD_REQUEST)

        request.user.set_password(new_pw)
        request.user.save()
        return Response({"message": "Password updated successfully."}, status=status.HTTP_200_OK)

    # ---------- Forgot Password ----------
    @action(detail=False, methods=["post"], permission_classes=[permissions.AllowAny], url_path="forgot-password")
    def forgot_password(self, request):
        """Send temporary password to user's email"""
        email = request.data.get("email")
        try:
            user = User.objects.get(email=email)
            temp_pass = user.make_random_password()
            user.set_password(temp_pass)
            user.save()

            send_mail(
                "Your new temporary password",
                f"Use this temporary password to log in: {temp_pass}",
                "no-reply@markethub.com",
                [email],
                fail_silently=True
            )

            return Response({"message": "Temporary password sent to your email."}, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({"error": "Email not found."}, status=status.HTTP_404_NOT_FOUND)

    # ---------- 🏪 Seller Profile ----------
    @action(detail=False, methods=["get", "put"], url_path="seller-profile")
    def seller_profile(self, request):
        """View or update the current seller's profile"""
        user = request.user

        profile, created = SellerProfile.objects.get_or_create(
            user=user,
            defaults={
                "full_name": user.get_full_name() or user.username,
                "email": user.email or "",
                "phone": "",
                "location": "",
                "national_id": "",
                "business_type": "Retail",
            },
        )

        if request.method == "GET":
            serializer = SellerProfileSerializer(profile)
            return Response(serializer.data, status=status.HTTP_200_OK)

        elif request.method == "PUT":
            serializer = SellerProfileSerializer(profile, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

    # ---------- 🛍️ Buyer Profile ----------
    @action(detail=False, methods=["get", "put"], url_path="buyer-profile")
    def buyer_profile(self, request):
        """View or update the current buyer's profile"""
        user = request.user

        # Ensure buyer profile exists
        profile, created = BuyerProfile.objects.get_or_create(
            user=user,
            defaults={
                "name": user.get_full_name() or user.username,
                "email": user.email or "",
                "phone": "",
                "location": "",
                "id_number": "",
            },
        )

        if request.method == "GET":
            serializer = BuyerProfileSerializer(profile)
            return Response(serializer.data, status=status.HTTP_200_OK)

        elif request.method == "PUT":
            serializer = BuyerProfileSerializer(profile, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
