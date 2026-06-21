from django import forms
from account_user.models import User
from django.core.exceptions import ValidationError

class Edite_user(forms.ModelForm):
    class Meta:
        model = User
        
        fields = ['first_name','last_name'  , 'image']
        
        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder':'نام خود را وارد کنید',
                'class':'input'
            }),
                'last_name': forms.TextInput(attrs={
                'placeholder':'نام خود را وارد کنید',
                'class':'input'
            }),
                'image': forms.FileInput(attrs={
                'placeholder':'عکس پروفایل خود را انتخاب کنید ',
                'class':'file-image'
            }),
        }
        
        labels={
            'first_name':'نام',
            'last_name':'نام خانوادگی'
        }
        
        
        
class Change_pasoword_User(forms.Form):
    prassword_one =forms.CharField(label="رمز عبور فعلی" , 
    widget=forms.TextInput(attrs={'class':'input' , 'placeholder':'رمز عبور فعلی  خود را وارد کنید'}))
    
    password = forms.CharField(label="رمز عبور",
    widget=forms.PasswordInput(attrs={'class':'input' ,'placeholder':'رمز عبور  خود را وارد کنید'}))
    
    confirm_password = forms.CharField(label=" تکرار رمز عبور",
    widget=forms.PasswordInput(attrs={'class':'input' ,'placeholder':'رمز عبور  خود را تکرار  کنید'}))
    
    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        
        if password == confirm_password:
            return confirm_password
        else:
            raise ValidationError('رمز عبور ها باید با هم برابر باشد')