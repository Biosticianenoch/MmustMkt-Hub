from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

# Initialize the router
router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')

# Define URL patterns
urlpatterns = [
    path('', include(router.urls)),
]
