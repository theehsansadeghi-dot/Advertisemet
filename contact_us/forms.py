from django import forms
from .models import Contact_Page


class Contact_user(forms.ModelForm):
    class Meta:
        model = Contact_Page
    
        fields = ['nazar']

        widgets ={

                'nazar' : forms.Textarea(attrs={
                'class' : 'text',
                'placeholder' : 'نظر  خود را وارد کنید'
            })            
        }
