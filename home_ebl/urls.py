from django.urls import path
from . import views

urlpatterns = [
    path('' , views.Home_Page.as_view() , name = "home_page"),
    path('cat/<str:cat>/' , views.Home_Page.as_view() , name = "prodct_category"),
    path('detail-product/<str:title>/' , views.Detail_Product_Advertisement.as_view() , name="prodct_detial"),
    path('to-puk-product/' , views.Form_To_Put_Product , name="to_put"),
    
]