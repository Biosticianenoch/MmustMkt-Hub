from django.contrib import admin
from django.utils.html import format_html
from .models import TopListing


@admin.register(TopListing)
class TopListingAdmin(admin.ModelAdmin):
    """
    Admin configuration for TopListing model
    Provides thumbnail previews, inline editing, filtering, and ordering.
    """
    list_display = (
        "id", "thumbnail", "name", "category",
        "price", "old_price", "discount", "rating",
        "is_new", "created_at"
    )
    list_display_links = ("id", "name")
    list_editable = ("discount", "rating", "is_new")
    list_filter = ("category", "is_new", "rating", "discount")
    search_fields = ("name", "category")
    ordering = ("-created_at",)

    fieldsets = (
        ("🛍️ Product Info", {
            "fields": ("name", "category", "price", "old_price", "discount", "rating", "is_new")
        }),
        ("🖼️ Media", {
            "fields": ("image",)
        }),
    )

    def thumbnail(self, obj):
        """Display image thumbnail in admin list"""
        if obj.image:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:6px;object-fit:cover;" />',
                obj.image.url
            )
        return "—"
    thumbnail.short_description = "Image"
