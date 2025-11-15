from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Verification, SellerProfile, BuyerProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Custom admin for User model with extra fields"""
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Extra Info", {"fields": ("role", "phone", "student_id", "is_verified")}),
    )
    list_display = ("username", "email", "role", "phone", "is_verified", "date_joined")
    list_filter = ("role", "is_verified", "date_joined")
    search_fields = ("username", "email", "phone", "student_id")


@admin.register(Verification)
class VerificationAdmin(admin.ModelAdmin):
    """Admin view for handling verification submissions"""
    list_display = ("user", "student_email", "status", "submitted_at")
    list_filter = ("status", "submitted_at")
    search_fields = ("user__username", "student_email")
    readonly_fields = ("submitted_at",)


@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    """Admin panel for managing seller profiles"""
    list_display = (
        "user",
        "full_name",
        "email",
        "phone",
        "location",
        "national_id",
        "business_type",
    )
    search_fields = ("full_name", "email", "phone", "business_type", "national_id")
    list_filter = ("business_type",)
    ordering = ("user",)


@admin.register(BuyerProfile)
class BuyerProfileAdmin(admin.ModelAdmin):
    """Admin panel for managing buyer profiles"""
    list_display = (
        "user",
        "name",
        "email",
        "phone",
        "location",
        "id_number",
    )
    search_fields = ("name", "email", "phone", "id_number")
    ordering = ("user",)