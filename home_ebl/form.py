from django import forms
from .models import Product

# تغییر از Form به ModelForm
class Form_Product(forms.ModelForm): 
    class Meta:
        model = Product
        fields = ['title', 'price', 'image']
        
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'input',
                'placeholder': 'نام محصول خود را وارد کنید'
            }),
            'price': forms.TextInput(attrs={ # بهتر است برای قیمت از NumberInput استفاده کنید
                'class': 'input',
                'placeholder': 'قیمت محصول خود را وارد کنید'
            }),
            'image': forms.FileInput(attrs={
                'class': 'file-img',
            }),
        }
        
        labels = {
            'title': 'نام محصول',
            'price': 'قیمت محصول',
            'image': 'عکس محصول' ,
            
# کلید باید نام فیلد در مدل باشد (image)، نه متن فارسی
        }
