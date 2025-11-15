from rest_framework import generics
from .models import ContactSeller
from .serializers import ContactSellerSerializer

class ContactSellerListCreateView(generics.ListCreateAPIView):
    queryset = ContactSeller.objects.all().order_by('-created_at')
    serializer_class = ContactSellerSerializer
