from django.shortcuts import render
from django.views.generic import TemplateView , CreateView , ListView
from .forms import Contact_user
from django.urls import reverse_lazy
from .models import Contact_Page
from account_user.models import User
# Create your views here.

class Contact_Us(CreateView):
    template_name = "contact_us.html"
    form_class = Contact_user
    success_url = reverse_lazy("contact_us")
    
    def form_valid(self, form):
        form.instance.user = self.request.user    
        return super().form_valid(form)
    
def Page_comment(request):
    contact = Contact_Page.objects.select_related('user').all()
    
    return render(request , "component/comment.html",{"comments":contact})

    