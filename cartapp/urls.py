from django.urls import path
from . import views

urlpatterns = [
    path('cartdetails',views.cart_details,name='cartdetails'),
    path('checkout', views.checkout, name='checkout'),
    path('add/<int:product_id>/',views.add_cart,name='addcart'),
    path('remove/<int:product_id>/',views.delete_cart,name='removecart'),
    path('minus/<int:product_id>/',views.min_cart,name='mincart'),


]