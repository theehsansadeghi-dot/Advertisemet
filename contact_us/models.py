from django.db import models
from account_user.models import User
# Create your models here.

class Contact_Page(models.Model):
    user = models.ForeignKey(User, verbose_name="کاربر", on_delete=models.CASCADE )

    nazar = models.TextField(verbose_name=("نظر"))
    created_at = models.DateTimeField(verbose_name=("زمان ثبت نظر"),auto_now_add=True)
    
    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'
        
        ordering = ['-created_at']
        
    def __str__(self):
        return self.user.username
    
    