from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.shortcuts import render , redirect
from django.contrib.auth.models import User,auth
from django.utils.http import url_has_allowed_host_and_scheme




def login(requist):
    if requist.method=='POST':
        username=requist.POST['username']
        password=requist.POST['password']
        next_url = requist.POST.get('next') or requist.GET.get('next')
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(requist,user)
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={requist.get_host()},
                require_https=requist.is_secure(),
            ):
                return redirect(next_url)
            return redirect('/')
        else:
            messages.info(requist,'Invalid details')
            return redirect('login')
    else:
        return render(requist,'login.html')



def register(requist):
    if requist.method=="POST":
        username=requist.POST['username']
        password = requist.POST['password']
        password2=requist.POST['password2']
        email = requist.POST['email']
        if password==password2:
            if User.objects.filter(username=username).exists():
                messages.info(requist,'Username already taken')
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                messages.info(requist,'Email already taken')
                return redirect('register')
            else:
                 user=User.objects.create_user(username=username,password=password,email=email)
                 user.save()
                 return redirect('/')
        else:
            messages.info(requist,'password not matched')
            return redirect('register')

    else:
         return render(requist,'Registration.html')


def _ensure_seller_group():
    from django.contrib.auth.models import Group, Permission
    from django.contrib.contenttypes.models import ContentType
    from product.models import product

    group, _ = Group.objects.get_or_create(name='Seller')
    product_ct = ContentType.objects.get_for_model(product)
    perms = Permission.objects.filter(
        content_type=product_ct,
        codename__in=['add_product', 'change_product', 'delete_product', 'view_product'],
    )
    group.permissions.add(*perms)
    return group


def seller_register(requist):
    if requist.method == "POST":
        username = requist.POST['username']
        password = requist.POST['password']
        password2 = requist.POST['password2']
        email = requist.POST['email']

        if password == password2:
            if User.objects.filter(username=username).exists():
                messages.info(requist, 'Username already taken')
                return redirect('seller_register')
            elif User.objects.filter(email=email).exists():
                messages.info(requist, 'Email already taken')
                return redirect('seller_register')
            else:
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    email=email,
                )
                user.save()
                seller_group = _ensure_seller_group()
                user.groups.add(seller_group)
                messages.success(requist, 'Seller account created. Please login to access the Seller Panel.')
                return redirect('login')
        else:
            messages.info(requist, 'password not matched')
            return redirect('seller_register')

    return render(requist, 'SellerRegistration.html')
def logout(requist):
    auth.logout(requist)
    return redirect('/')
