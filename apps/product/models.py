from django.db import models
import uuid
class Category(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )
    image = models.ImageField(
        upload_to="category",
        verbose_name='ФОто'
    )
    crated_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"

class Types(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )
    description = models.TextField(verbose_name="Описание")
    Category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="Iypes_type")
    creadit_ad = models.DateTimeField(auto_now_add=True,verbose_name='дата создания')

    def __str__(self):
        return self.title
    
class Product(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )
    description = models.TextField(verbose_name="Описание")
    Category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="Product_type")
    creadit_ad = models.DateTimeField(auto_now_add=True,verbose_name='дата создания')
    Types_Product = models.ForeignKey(Types,on_delete=models.CASCADE,related_name="Product_type")
    prici = models.CharField(max_length=30)
    uuid = models.UUIDField(default=uuid.uuid4,editable=False,unique=True)
    creadet_ad = models.DateTimeField(auto_now_add=True)
    in_activ = models.BooleanField(default=False, )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "прадуки"
        verbose_name_plural = "Прадукт"

class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, 
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(
        upload_to='product'
    )

    class Meta:
        verbose_name = 'Фото продукта'
        verbose_name_plural = 'Фото продукта'