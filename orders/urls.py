from django.urls import path
from .views import (
    OrderCreateView,
    MyOrdersView,
    TrackOrderView,
    SellerOrdersView,
    AuthenticatedOrderSearchView,   # ✅ Import new search view
)

urlpatterns = [
    # 🛒 Create a new order
    path("", OrderCreateView.as_view(), name="order-create"),

    # 📦 View all orders made by the logged-in buyer
    path("mine/", MyOrdersView.as_view(), name="my-orders"),

    # 🚚 Track order status by ID
    path("track/<int:pk>/", TrackOrderView.as_view(), name="track-order"),

    # 🧾 Seller view - orders that include their products
    path("seller/", SellerOrdersView.as_view(), name="seller-orders"),

    # 🔍 Search buyer orders by name (authenticated)
    path("search/", AuthenticatedOrderSearchView.as_view(), name="order-search"),
]
