from rest_framework import generics
from .models import TopListing
from .serializers import TopListingSerializer


class TopListingListView(generics.ListAPIView):
    """
    GET /api/toplistings/
    Returns a list of top listings (ordered by newest first)
    """
    queryset = TopListing.objects.all().order_by('-created_at')
    serializer_class = TopListingSerializer
