from django.urls import path
from . import views

urlpatterns = [
    path('contact/' , views.Contact_Us.as_view() , name="contact_us")
]