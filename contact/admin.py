from django.contrib import admin
from .models import ContactSeller

@admin.register(ContactSeller)
class ContactSellerAdmin(admin.ModelAdmin):
    list_display = ('seller_name', 'created_at')
    search_fields = ('seller_name',)
    list_filter = ('created_at',)
