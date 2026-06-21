from django.db import models

# Create your models here.

class Product(models.Model):
    image = models.ImageField(upload_to='product/user', verbose_name='عکس محصول')
    title = models.CharField(verbose_name="نام محصول", max_length=150)
    price = models.IntegerField(verbose_name='قیمت محصول')
    is_active = models.BooleanField(verbose_name='فعال/غیرفعال' ,null=True , blank=True)
    
    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'
        
    def __str__(self):
        return self.title