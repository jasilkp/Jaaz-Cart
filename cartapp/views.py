from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.urls import reverse
from product.models import *
from .models import *
from django.core.exceptions import ObjectDoesNotExist

# Create your views here.
def _redirect_login(request, message):
    messages.info(request, message)
    return redirect_to_login(request.get_full_path(), login_url=reverse('login'))


def cart_details(request,total=0,count=0,ct_items=None):
    if not request.user.is_authenticated:
        return _redirect_login(request, 'Please login to view your cart.')

    ct_items = cartdetails.objects.none()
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
    if not request.user.is_authenticated:
        return _redirect_login(request, 'Please login to add products to your cart.')

    prod = get_object_or_404(product, id=product_id)

    if hasattr(prod, 'available') and not prod.available:
        messages.info(request, 'This product is not available.')
        return redirect('cartdetails')

    if getattr(prod, 'stock', 0) < 1:
        messages.info(request, 'This product is out of stock.')
        return redirect('cartdetails')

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
        else:
            messages.info(request, 'Maximum available stock reached.')
    except cartdetails.DoesNotExist:
        c_items = cartdetails.objects.create(prodt=prod, quantity=1, cart=ct)

    return redirect('cartdetails')



def delete_cart(request , product_id):
   if not request.user.is_authenticated:
       return _redirect_login(request, 'Please login to manage your cart.')

   try:
       ct = cartbasic.objects.get(cart_id=c_id(request))
       prod = get_object_or_404(product, id=product_id)
       c_items = cartdetails.objects.get(prodt=prod, cart=ct)
       c_items.delete()
   except (cartbasic.DoesNotExist, cartdetails.DoesNotExist):
       pass
   return redirect('cartdetails')

def min_cart(request,product_id):
    if not request.user.is_authenticated:
        return _redirect_login(request, 'Please login to manage your cart.')

    try:
        ct = cartbasic.objects.get(cart_id=c_id(request))
        prod = get_object_or_404(product, id=product_id)
        c_items = cartdetails.objects.get(prodt=prod, cart=ct)
        if c_items.quantity > 1:
            c_items.quantity -= 1
            c_items.save()
        else:
            c_items.delete()
    except (cartbasic.DoesNotExist, cartdetails.DoesNotExist):
        pass
    return redirect('cartdetails')


def checkout(request):
    if not request.user.is_authenticated:
        return _redirect_login(request, 'Please login to checkout.')

    total = 0
    count = 0
    ct_items = cartdetails.objects.none()

    try:
        ct = cartbasic.objects.get(cart_id=c_id(request))
        ct_items = cartdetails.objects.filter(cart=ct, active=True)
        for i in ct_items:
            total += (i.prodt.price * i.quantity)
            count += i.quantity
    except ObjectDoesNotExist:
        ct_items = cartdetails.objects.none()

    if not ct_items.exists():
        messages.info(request, 'Your cart is empty.')
        return redirect('cartdetails')

    if request.method == 'POST':
        ct_items.update(active=False)
        messages.success(request, 'Order placed successfully (demo checkout).')
        return redirect('cartdetails')

    return render(request, 'checkout.html', {'ci': ct_items, 't': total, 'cn': count})