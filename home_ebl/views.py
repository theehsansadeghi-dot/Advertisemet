from django.shortcuts import render , redirect
from django.views.generic import TemplateView , ListView , View
from .models import Product
from .form import Form_Product
# Create your views here.

        

class Home_Page(ListView):
    template_name = 'home.html'
    context_object_name = "products"
    paginate_by = 2
    model = Product
    
    def get_queryset(self):
        queryset = Product.objects.all()
        
        search_query = self.request.GET.get("q")
        if search_query :
            queryset = queryset.filter(title__icontains = search_query)
        return queryset
    
    def get_context_data(self, **kwargs):
        
        context = super().get_context_data(**kwargs)
        
        context['forms'] = Form_Product()
        return context
    
    def post(self,request , *args, **kwargs):
            form = Form_Product(request.POST , request.FILES)
            if form.is_valid():
                form.save()
                
                return redirect("home_page")
            
            context = self.get_context_data(form=form)
            return self.render_to_response(context)
    
    
    
    
def component_filter_partial(request):
    return render(request , 'component/component_detail.html')