from django.db import models

# Create your models here.

class Contact_Page(models.Model):
    username = models.CharField(verbose_name=("نام کاربری"), max_length=150)
    name = models.CharField(verbose_name=("نام و نام خانواگی"), max_length=150)
    nazar = models.TextField(verbose_name=("نظر"))
    created_at = models.DateTimeField(verbose_name=("زمان ثبت نظر"),auto_now_add=True)
    
    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'
        
        ordering = ['-created_at']
        
    def __str__(self):
        return self.username
    
    