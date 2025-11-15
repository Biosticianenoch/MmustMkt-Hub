# contact/urls.py  (example)
from django.urls import path
from .views import ContactSellerListCreateView

urlpatterns = [
    path('', ContactSellerListCreateView.as_view(), name='contact-seller'),
]
