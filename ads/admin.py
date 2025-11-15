from django.contrib import admin
from django.utils.html import format_html
from .models import Ad


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    """🎯 Custom admin panel for Ad model."""
    
    list_display = ("title", "preview_image", "short_description", "target_audience", "duration_days", "budget_kes", "created_at")
    search_fields = ("title", "description", "target_audience")
    list_filter = ("target_audience", "created_at")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
    list_per_page = 10

    fieldsets = (
        ("Ad Information", {
            "fields": (
                "title",
                "description",
                "image",
                "target_audience",
                "duration_days",
                "budget_kes",
            )
        }),
        ("Timestamps", {
            "fields": ("created_at",),
            "classes": ("collapse",)
        }),
    )

    def short_description(self, obj):
        """📝 Show a shortened description in the list view."""
        if obj.description:
            return (obj.description[:75] + "...") if len(obj.description) > 75 else obj.description
        return "—"
    short_description.short_description = "Description"

    def preview_image(self, obj):
        """🖼️ Display an image preview thumbnail."""
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 80px; height: 50px; object-fit: cover; border-radius: 5px;" />',
                obj.image.url
            )
        return "—"
    preview_image.short_description = "Image Preview"
