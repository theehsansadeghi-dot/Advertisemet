from django.urls import path
from . import views

urlpatterns = [
    path('' , views.Home_Page.as_view() , name = "home_page"),
    path('cat/<str:cat>/' , views.Home_Page.as_view() , name = "prodct_category"),
    
]