from django.shortcuts import render , redirect
from django.views.generic import TemplateView , View
from .forms import Edite_user 
from django.contrib.auth import logout
from django.urls import reverse
# Create your views here.


class User_panel_Page(View):
    def get(self,request):
        profile = request.user
        data_context = Edite_user(instance=profile)
        context = {
            'forms':data_context,
            'profile':profile
        }
        return render(request , 'user_panel_account.html' , context)        
        
    def post(self,request):
        profile = request.user
        data_context = Edite_user(request.POST , request.FILES , instance=profile)
        if data_context.is_valid():
            data_context.save(commit=True)
            
        context = {
            'forms':data_context,
            'profile':profile
        }
        return render(request , 'user_panel_account.html' , context) 
        