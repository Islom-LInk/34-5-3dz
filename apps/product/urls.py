from django.urls import path
from apps.product.views import CategoryAPIView, TypesAPIView, ProductAPIView, ProductImageAPIView

urlpatterns = [
    path("category-list/", CategoryAPIView.as_view(), name="category-list"),
    path("types-list/", TypesAPIView.as_view(), name="types-list"),
    path("Product-list/", ProductAPIView.as_view(), name="Product-list"),
    path("ProductImage-list/", ProductImageAPIView.as_view(), name="ProductImage-list"),
]