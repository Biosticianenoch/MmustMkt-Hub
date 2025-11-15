from rest_framework import viewsets, permissions, filters
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    Handles CRUD for products and supports filtering, search, and seller views.
    """
    queryset = Product.objects.all().order_by('-date_added')
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

    # Add search & filter capabilities
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description', 'category', 'location', 'seller']
    ordering_fields = ['price', 'date_added', 'name']

    def get_queryset(self):
        """
        Optional filtering by category or seller for dashboards.
        Example:
          /api/products/?category=Food
          /api/products/?seller=Ogechi
        """
        queryset = super().get_queryset()
        category = self.request.query_params.get('category')
        seller = self.request.query_params.get('seller')

        if category and category.lower() != "all":
            queryset = queryset.filter(category__iexact=category)

        if seller:
            queryset = queryset.filter(seller__iexact=seller)

        return queryset
