from django.shortcuts import render,redirect,get_object_or_404
from product.models import *
from .models import *
from django.core.exceptions import ObjectDoesNotExist

# Create your views here.
def cart_details(request,total=0,count=0,ct_items=None):
    try:
        ct=cartbasic.objects.get(cart_id=c_id(request))
        ct_items=cartdetails.objects.filter(cart=ct,active=True)
        for i in ct_items:
            total +=(i.prodt.price*i.quantity)
            count+=i.quantity
    except ObjectDoesNotExist:
        pass
    return render(request,'cartog.html',{'ci':ct_items,'t':total,'cn':count})


def c_id(request):
    ct_id=request.session.session_key
    if not ct_id:
        ct_id=request.session.create()
    return ct_id

def add_cart(request, product_id):
    prod = product.objects.get(id=product_id)
    try:
        ct = cartbasic.objects.get(cart_id=c_id(request))
    except cartbasic.DoesNotExist:
        ct = cartbasic.objects.create(cart_id=c_id(request))
        ct.save()

    try:
        c_items = cartdetails.objects.get(prodt=prod, cart=ct)
        if c_items.quantity < c_items.prodt.stock:
            c_items.quantity += 1
            c_items.save()
    except cartdetails.DoesNotExist:
        c_items = cartdetails.objects.create(prodt=prod, quantity=1, cart=ct)

    return redirect('cartdetails')



def delete_cart(request , product_id):
   ct=cartbasic.objects.get(cart_id=c_id(request))
   prod=get_object_or_404(product,id=product_id)
   c_items=cartdetails.objects.get(prodt=prod,cart=ct)
   c_items.delete()
   return redirect('cartdetails')

def min_cart(request,product_id):
    ct = cartbasic.objects.get ( cart_id=c_id ( request ) )
    prod = get_object_or_404 ( product , id=product_id )
    c_items = cartdetails.objects.get ( prodt=prod , cart=ct )
    if c_items.quantity>1:
        c_items.quantity-=1
        c_items.save()
    else:
        c_items.delete()
    return redirect('cartdetails')