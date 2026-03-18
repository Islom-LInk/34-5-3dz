from django.shortcuts import render
from rest_framework.generics import (
    ListAPIView, CreateAPIView, UpdateAPIView,DestroyAPIView
    
    )

from apps.product.serializers import (
    CategorySerializers,
    TypesSerializers,
    ProductSerializer,
    ProductImageSerializer,
    ProductCreateSerializer
)
from apps.product.models import Category, Types, Product, ProductImage


class CategoryAPIView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers


class TypesAPIView(ListAPIView):
    queryset = Types.objects.all()
    serializer_class = TypesSerializers


class ProductAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductImageAPIView(ListAPIView):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer


class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializer

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx['request'] = self.request
        return ctx


class ProductUpdateAPIView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializer

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"


class ProductDeleteAPIView(DestroyAPIView):
    queryset = Product.objects.all()

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"