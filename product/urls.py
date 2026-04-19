from django.urls import path
from . import views


urlpatterns=[
    path('searching',views.searching,name='search'),

    # Seller / Client module
    path('seller/', views.seller_dashboard, name='seller_dashboard'),
    path('seller/products/new/', views.seller_product_create, name='seller_product_create'),
    path('seller/products/<int:product_id>/edit/', views.seller_product_update, name='seller_product_update'),
    path('seller/products/<int:product_id>/delete/', views.seller_product_delete, name='seller_product_delete'),

    path('',views.home,name='home'),
    path('<slug:c_slug>/',views.home,name='pr_cart'),
    path('<slug:c_slug>/<slug:product_slug>',views.productdetails,name='details'),
]
