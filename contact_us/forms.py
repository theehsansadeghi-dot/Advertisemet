from django import forms
from .models import Contact_Page


class Contact_user(forms.ModelForm):
    class Meta:
        model = Contact_Page
    
        fields = ['username' , 'name' , 'nazar']

        widgets ={
            'username' : forms.TextInput(attrs={
                'class' : 'input',
                'placeholder' : 'نام کاربری خود را وارد کنید'
            }),
                'name' : forms.TextInput(attrs={
                'class' : 'input',
                'placeholder' : 'نام و نام خانوادگی خود را وارد کنید'
            }),
                'nazar' : forms.Textarea(attrs={
                'class' : 'text',
                'placeholder' : 'نظر  خود را وارد کنید'
            })            
        }
    labels = {
        'username':'نام کاربری',
        'name':'نام و نام خانوداگی'
    }