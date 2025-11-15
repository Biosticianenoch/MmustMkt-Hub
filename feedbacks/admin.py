from django.contrib import admin
from .models import Feedback, ContactMessage, NewsletterSubscriber

# 💬 Feedback Admin
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "rating", "created_at")
    search_fields = ("name", "email", "message")
    list_filter = ("rating", "created_at")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
    list_per_page = 20

    fieldsets = (
        ("🧍‍♂️ Customer Info", {"fields": ("name", "email")}),
        ("💬 Feedback Message", {"fields": ("message", "rating")}),
        ("🕒 System Info", {"fields": ("created_at",)}),
    )

# 📞 Contact Message Admin
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
    list_per_page = 20

# 📰 Newsletter Subscriber Admin
@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "subscribed_at")
    search_fields = ("email",)
    readonly_fields = ("subscribed_at",)
    ordering = ("-subscribed_at",)
    list_per_page = 25
