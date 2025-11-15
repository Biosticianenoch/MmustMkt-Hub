from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.conf import settings
from django.conf.urls.static import static

# 🔐 JWT Authentication
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView
from users.views import CustomTokenObtainPairView  # custom JWT login


# ============================
# 🌍 Root Health Check
# ============================
def home(request):
    """Simple health check or welcome endpoint."""
    return JsonResponse({
        "status": "ok",
        "message": "Welcome to MMUST MarketHub Backend 🚀",
        "version": "2.0.0 (Paystack Edition)"
    })


# ============================
# 🧭 API Overview Endpoint
# ============================
def api_root(request):
    """Provides a list of all available API routes."""
    return JsonResponse({
        "message": "Welcome to MMUST MarketHub API 🚀 (Now powered by Paystack)",
        "available_endpoints": {
            # --- 🔐 Authentication ---
            "User Registration": "/api/users/register/",
            "User Login (JWT)": "/api/auth/token/",
            "Refresh Token": "/api/auth/token/refresh/",
            "Verify Token": "/api/auth/token/verify/",

            # --- 👤 Users ---
            "Account Verification": "/api/users/verify/",
            "Change Password": "/api/users/change-password/",
            "Forgot Password": "/api/users/forgot-password/",
            "Seller Profile": "/api/users/seller-profile/",
            "Buyer Profile": "/api/users/buyer-profile/",

            # --- 🛍️ Products ---
            "All Products": "/api/products/",
            "My Products (Seller)": "/api/products/mine/",

            # --- 🧾 Orders ---
            "Orders": {
                "Create Order": "/api/orders/",
                "My Orders": "/api/orders/mine/",
                "Track Order": "/api/orders/track/<id>/",
                "Seller Orders": "/api/orders/seller/",
                "Search Orders": "/api/orders/search/",
            },

            # --- 📢 Ads ---
            "Ads": "/api/ads/",

            # --- 💬 Feedbacks & Contact ---
            "Feedbacks": "/api/feedbacks/",
            "Contact Form": "/api/feedbacks/contact/",
            
            # --- 📰 Newsletter ---
            "Newsletter Subscription": "/api/feedbacks/newsletter/subscribe/",

            # --- 🏆 Top Listings ---
            "Top Listings": "/api/toplistings/",

            # --- 💳 Payments (Paystack) ---
            "Payments": {
                "Initialize Payment": "/api/payments/init/",
                "Callback (Webhook)": "/api/payments/callback/",
                "Verify Transaction": "/api/payments/verify/<reference>/",
            },

            # --- ⚙️ Admin & Media ---
            "Admin Panel": "/admin/",
            "Media Files": "/media/",
        }
    })


# ============================
# 🌐 URL Patterns
# ============================
urlpatterns = [
    # Root & Health
    path("", home, name="home"),
    path("api/", api_root, name="api-root"),
    path("api/health/", home, name="health-check"),

    # Django Admin
    path("admin/", admin.site.urls),

    # --- Modular App Routes ---
    path("api/users/", include("users.urls")),
    path("api/products/", include("products.urls")),
    path("api/orders/", include("orders.urls")),
    path("api/ads/", include("ads.urls")),
    path("api/feedbacks/", include("feedbacks.urls")),  # Feedback + Contact + Newsletter
    path("api/payments/", include("payments.urls")),    # ✅ Paystack routes (replaced M-Pesa)
    path("api/toplistings/", include("toplistings.urls")),
    path("api/contact/", include("contact.urls")),

    # --- JWT Authentication ---
    path("api/auth/token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/token/verify/", TokenVerifyView.as_view(), name="token_verify"),

    # --- DRF Browsable API login ---
    path("api/auth/", include("rest_framework.urls")),
]


# ============================
# 🖼️ Media Files (Development)
# ============================
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
