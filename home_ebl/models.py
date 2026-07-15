from django.db import models
from django.utils.text import slugify
from django.urls import reverse
from django.core.validators import validate_unicode_slug
# Create your models here.

class Product(models.Model):
    image = models.ImageField(upload_to='product/user', verbose_name='عکس محصول')
    title = models.CharField(verbose_name="نام محصول", max_length=150 , unique=True)
    price = models.IntegerField(verbose_name='قیمت محصول')
    is_active = models.BooleanField(verbose_name='فعال/غیرفعال' ,null=True , blank=True)
    text_description = models.TextField(verbose_name='توضیحات')
    phone_number = models.CharField(verbose_name='شماره تلفن',max_length=50)


    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'
        
    def __str__(self):
        return self.title