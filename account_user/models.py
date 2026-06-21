from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    username = models.CharField(max_length=150 , verbose_name='نام کاربری', unique=True , blank=True)
    image = models.ImageField(upload_to='user/profile',verbose_name="عکس پروفایل" , null=True , blank=True)
    adress = models.TextField(verbose_name=("ادرس") , null=True)
    
    
    def __str__(self):
        return self.username