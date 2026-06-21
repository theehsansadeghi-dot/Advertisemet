from django.urls import path
from . import views

urlpatterns = [
    path('rigster/' , views.Rigster_Account_Page.as_view() , name = "rigster_form"),
    path('login/' , views.Login_Account_Page.as_view() , name = "login_form"),
    path('forget-pass/' , views.Change_Password.as_view() , name = "change_pass"),
    path('logout/' , views.Login_Account_Page.as_view() , name = "logout_form"),
    path('change_pass/' , views.User_Change_Pass.as_view() , name = "pass_change"),
    
]