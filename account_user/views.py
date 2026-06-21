from django.shortcuts import render , redirect
from django.urls import reverse
from django.views.generic import TemplateView , View
from .forms import Rigster_Page , Login_Page , Change_Or_Forget_Pass , Panel_User_Page
from .models import User
from django.contrib.auth import login , logout
from django.core.exceptions import ValidationError
# Create your views here.

class Rigster_Account_Page(View):
    def get(self, request):
        rigster_form = Rigster_Page()
        return render(request , 'rigster_account.html' , {'rigster_form':rigster_form})
    
    def post(self , request):
        rigster_form = Rigster_Page(request.POST)
        if rigster_form.is_valid():
            username = rigster_form.cleaned_data.get('username')
            
            exsist = User.objects.filter(username__iexact = username).exists()
            
            if exsist:
                rigster_form.add_error('username' , 'نام کاربری تکراری میباشد')
                return render(request , 'rigster_account.html' , {'rigster_form':rigster_form})
            else:
                set_user = User(username = username)
                password = rigster_form.cleaned_data.get('password')
                set_user.set_password(password)
                set_user.is_active = True
                set_user.save()
                return redirect(reverse("login_form"))
        return render(request , 'rigster_account.html' , {'rigster_form':rigster_form})
    
    
class Login_Account_Page(View):
    def get(self , request):
        login_form = Login_Page()
        return render(request , 'login_account.html' , {'login_form':login_form})
    def post(self , request):
        login_form = Login_Page(request.POST)
        if login_form.is_valid():
            username = login_form.cleaned_data.get('username')
            password = login_form.cleaned_data.get('password')
            
            exists = User.objects.filter(username__iexact=username).first()
            if exists:
                check_user_pass = exists.check_password(password)
                if check_user_pass:
                    login(request , exists)
                    return redirect(reverse('home_page'))
                else:
                    login_form.add_error(None , 'نام کاربری یا رمز عبور شما اشتباه می باشد')
            else:
                login_form.add_error(None , 'نام کاربری یا رمز عبور شما اشتباه می باشد')
        return render(request , 'login_account.html' , {'login_form':login_form})
    
    
class Change_Password(View):
    def get(self , request):
        Forget_pass = Change_Or_Forget_Pass()
        return render(request , 'change_pass.html' , {'forget_pass':Forget_pass})
    def post(self , request):
        Forget_pass = Change_Or_Forget_Pass(request.POST)
        if Forget_pass.is_valid():
            username = Forget_pass.cleaned_data.get('username')
            password = Forget_pass.cleaned_data.get('password')
            
            exsist = User.objects.filter(username__iexact=username).first()
            if exsist:
                if exsist.check_password(password):
                    Forget_pass.add_error('password','شما حسابی دارید و نمیتونید رمز جدید بسازید')
                else:
                    exsist.set_password(password)
                    exsist.save()
                    return redirect(reverse("login_form"))
            else:
                Forget_pass.add_error('username','شما با این نام کاربری حسابی ندارید')
        return render(request , 'change_pass.html' , {'forget_pass':Forget_pass})
        
    
class Logout(View):
    def get(self , request):
        logout(request)
        return redirect(reverse('login_page'))
    
    
class User_Change_Pass(View):
    def get(self, request):
        context = {
            'forms': Panel_User_Page()
        }
        return render(request, 'change_pass_panel.html', context)

    def post(self, request):
        form = Panel_User_Page(request.POST)
        if form.is_valid():
            current_password = request.user
            if current_password.check_password(form.cleaned_data.get('prassword_one')):
                current_password.set_password(form.cleaned_data.get('password'))
                current_password.save()
                logout(request)
                return redirect(reverse('login_form'))
            else:
                form.add_error('prassword_one', 'رمز عبور فعلی شما درست نیست')
        
        # اگر فرم نامعتبر بود یا رمز اشتباه بود، فرم پر شده را نمایش بده
        context = {
            'forms': form
        }
        return render(request, 'change_pass_panel.html', context)
