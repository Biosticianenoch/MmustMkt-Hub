from django.urls import path
from .views import TopListingListView

urlpatterns = [
    path('', TopListingListView.as_view(), name='top-listings'),
]
