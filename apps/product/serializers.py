from rest_framework import serializers
from apps.product.models import Category, Types, ProductImage, Product


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'title', 'image', 'created_at']


class TypesSerializers(serializers.ModelSerializer):
    class Meta:
        model = Types
        fields = ['id', 'title', 'description', 'Category', 'created_at']


class ProductImageSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'product']

    def get_image(self, obj):
        request = self.context.get("request")
        if obj.image:
            url = obj.image.url
            return request.build_absolute_uri(url) if request else url
        return None


class ProductSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'in_active', 'created_at', 'uuid',
            'price', 'Types_Product', 'Category',
            'description', 'first_image', 'images'
        ]

    def get_first_image(self, obj):
        first_img = obj.images.first()
        request = self.context.get("request")

        if first_img and first_img.image:
            url = first_img.image.url
            return request.build_absolute_uri(url) if request else url
        return None


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["title", "description", "Category", "Types_Product", "price", "uuid"]

    def validate_price(self, value):
        try:
            num = float(str(value).replace(",", "."))
        except ValueError:
            raise serializers.ValidationError("Цена должна быть числом")

        if num <= 0:
            raise serializers.ValidationError("Цена должна быть больше 0")

        return value

    def validate(self, attrs):
        category = attrs.get("Category")
        types_product = attrs.get("Types_Product")

        if category and types_product and types_product.Category_id != category.id:
            raise serializers.ValidationError({
                "Types_Product": "Этот тип не принадлежит этой категории"
            })

        return attrs


