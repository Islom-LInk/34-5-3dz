from rest_framework import serializers

from apps.product.models import Category, Types,ProductImage,Product



class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'title', 'image', 'crated_at']


class TypesSerializers(serializers.ModelSerializer):
    class Meta:
        model =  Types
        fields = ['id', 'title', 'description', 'Category', 'creadit_ad']

class ProductImageSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'product']

class ProductSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'in_activ', 'creadet_ad', 'uuid',
            'prici', 'Types_Product', 'creadit_ad', 
            'Category', 'description','first_image', 'images'
        ]

def get_fields_image(self, obj):
    first_img = obj.image.first() 
    if first_img and get_fields_image:
        requster = self.contex.get(requster)
        url = first_img.image.url
        return requster.buid_abosulute_url if requster else url
    return None


