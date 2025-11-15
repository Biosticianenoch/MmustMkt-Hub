from rest_framework import generics, permissions, parsers
from .models import Ad
from .serializers import AdSerializer

class AdListCreateView(generics.ListCreateAPIView):
    """
    GET  → List all ads (newest first)
    POST → Create a new advertisement campaign
    """
    queryset = Ad.objects.all().order_by("-created_at")
    serializer_class = AdSerializer
    permission_classes = [permissions.AllowAny]  # public access
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]  # ✅ handle image uploads

    def perform_create(self, serializer):
        """
        Hook to handle post-save logic when an Ad is created.
        """
        ad = serializer.save()
        # (Optional) Add custom logic — e.g. notify admin, track analytics, etc.
        return ad
