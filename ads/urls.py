from django.urls import path
from .views import AdListCreateView

urlpatterns = [
    # /api/ads/
    path("", AdListCreateView.as_view(), name="ads-list-create"),
]
