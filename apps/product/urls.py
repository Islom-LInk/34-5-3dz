from django.urls import path
from apps.product.views import ( 
    CategoryAPIView, TypesAPIView, ProductAPIView,
    ProductImageAPIView, ProductCreateAPIView,
    ProductUpdateAPIView,ProductDeleteAPIView
)
urlpatterns = [
    path("category-list/", CategoryAPIView.as_view(), name="category-list"),
    path("types-list/", TypesAPIView.as_view(), name="types-list"),
    path("Product-list/", ProductAPIView.as_view(), name="Product-list"),

    path("Product-Create/", ProductCreateAPIView.as_view(), name="Create"),
    path("Product-detail/<uuid:uuid>/", ProductImageAPIView.as_view(), name="Image"),
    path("Product-detail/<uuid:uuid>/update", ProductUpdateAPIView.as_view(), name="Update"),
    path("Product-detail/<uuid:uuid>/Delete", ProductDeleteAPIView.as_view(), name="Delete")
]