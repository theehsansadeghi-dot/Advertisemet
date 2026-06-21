from django import forms
from django.core.exceptions import ValidationError

class Rigster_Page(forms.Form):
    username =forms.CharField(label="نام کاربری" , 
    widget=forms.TextInput(attrs={'class':'input' , 'placeholder':'نام کاربری خود را وارد کنید'}))
    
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
        
        
class Login_Page(forms.Form):
    username =forms.CharField(label="نام کاربری" , 
    widget=forms.TextInput(attrs={'class':'input' , 'placeholder':'نام کاربری خود را وارد کنید'}))
    
    password = forms.CharField(label="رمز عبور",
    widget=forms.PasswordInput(attrs={'class':'input' ,'placeholder':'رمز عبور  خود را وارد کنید'}))
    
    
    
class Change_Or_Forget_Pass(forms.Form):
    username =forms.CharField(label="نام کاربری" , 
    widget=forms.TextInput(attrs={'class':'input' , 'placeholder':'نام کاربری خود را وارد کنید'}))
    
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
        
        
class Panel_User_Page(forms.Form):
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