from django.shortcuts import render
from rest_framework.generics import ListAPIView

from apps.product.serializers import CategorySerializers,TypesSerializers,ProductSerializer,ProductImageSerializer
from apps.product.models import Category,Types,Product,ProductImage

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