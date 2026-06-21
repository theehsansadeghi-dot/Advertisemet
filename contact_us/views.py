from django.shortcuts import render
from django.views.generic import TemplateView , CreateView , ListView
from .forms import Contact_user
from django.urls import reverse_lazy
from .models import Contact_Page
# Create your views here.

class Contact_Us(CreateView):
    template_name = "contact_us.html"
    form_class = Contact_user
    success_url = reverse_lazy("contact_us")
    
    
class Comments_Users_Page(ListView):
    template_name = "component/comment.html"
    context_object_name = "comments"
    
    def get_queryset(self):
        return  Contact_Page.objects.all()

    