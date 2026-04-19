from django.contrib import admin
from .models import *


# Register your models here.
class catadmin( admin.ModelAdmin ):
    list_display = ['name' ,'slug']
    prepopulated_fields = {'slug': ('name',)}
admin.site.register ( category , catadmin )

class productadmin( admin.ModelAdmin ):
    list_display = ['name' , 'price' , 'stock','image', 'seller', 'brand', 'movement', 'strap', 'case_size']
    list_editable = ['price','stock','image', 'seller', 'brand', 'movement', 'strap', 'case_size']
    prepopulated_fields = {'slug': ('name',)}
admin.site.register ( product , productadmin )
