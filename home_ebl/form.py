from django import forms
from .models import Product

# تغییر از Form به ModelForm
class Form_Product(forms.ModelForm): 
    class Meta:
        model = Product
        fields = ['title', 'price', 'image' ,'phone_number', 'text_description' ]
        
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'input',
                'placeholder': 'نام محصول خود را وارد کنید'
            }),
            'price': forms.TextInput(attrs={ # بهتر است برای قیمت از NumberInput استفاده کنید
                'class': 'input',
                'placeholder': 'قیمت محصول خود را وارد کنید'
            }),
                'phone_number': forms.TextInput(attrs={ # بهتر است برای قیمت از NumberInput استفاده کنید
                'class': 'input',
                'placeholder': ' شماره تلفن خود را وارد کنید'
            }),
                'text_description': forms.Textarea(attrs={ # بهتر است برای قیمت از NumberInput استفاده کنید
                'class': 'input',
                'placeholder': ' توضیحات خود را وارد کنید'
            }),
            'image': forms.FileInput(attrs={
                'class': 'input',
            }),
        }
        
        labels = {
            'title': 'نام محصول',
            'price': 'قیمت محصول',
            'image': 'عکس محصول' ,
            
# کلید باید نام فیلد در مدل باشد (image)، نه متن فارسی
        }
