from django.contrib import admin
from django.utils.html import format_html
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'image_preview',
        'name',
        'category',
        'price',
        'seller',
        'location',
        'date_added',
    )
    list_filter = ('category', 'location', 'date_added')
    search_fields = ('name', 'seller', 'location', 'category')
    readonly_fields = ('date_added', 'image_preview')
    ordering = ('-date_added',)

    fieldsets = (
        ('Product Details', {
            'fields': ('name', 'category', 'price', 'seller', 'location', 'description')
        }),
        ('Media', {
            'fields': ('image', 'image_preview')
        }),
        ('Metadata', {
            'fields': ('date_added',),
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<a href="{}" target="_blank">'
                '<img src="{}" style="width:70px; height:70px; object-fit:cover; border-radius:6px; box-shadow:0 0 4px #ccc;" />'
                '</a>',
                obj.image.url, obj.image.url
            )
        return format_html('<span style="color:#888;">No image</span>')

    image_preview.short_description = "Image Preview"
