from django.contrib import admin


from apps.product.models import Category,ProductImage,Product,Types

admin.site.register(Category)
admin.site.register(Types)
admin.site.register(Product)
admin.site.register(ProductImage)