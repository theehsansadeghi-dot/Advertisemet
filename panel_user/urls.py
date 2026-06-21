from django.urls import path
from . import views

urlpatterns = [
    path('user-panel' , views.User_panel_Page.as_view() , name = "user"),
    
]