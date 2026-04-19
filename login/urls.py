from django.urls import path

from login import views

urlpatterns = [
    path('register',views.register,name='register'),
    path('seller/register', views.seller_register, name='seller_register'),
    path('login',views.login,name='login'),
    path('logout',views.logout,name='logout'),

]