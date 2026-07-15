from django.shortcuts import render , redirect , get_object_or_404
from django.views.generic import TemplateView , ListView , View , DetailView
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
    
    def post(self,request , *args, **kwargs):
            form = Form_Product(request.POST , request.FILES)
            if form.is_valid():
                form.save()
                
                return redirect("home_page")
            
            context = self.get_context_data(form=form)
            return self.render_to_response(context)
    
    
    
class Detail_Product_Advertisement(DetailView):
    template_name = "detail_product.html"
    model = Product
    context_object_name = 'product'
    
    def get_object(self, queryset =None):
        title = self.kwargs.get('title')
        return get_object_or_404(self.model , title=title)    
    
def component_filter_partial(request):
    return render(request , 'component/component_detail.html')


def Form_To_Put_Product(request):
    return render(request , 'advertiement_product.html' , {'forms':Form_Product()})

