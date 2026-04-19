from django.db.models import Q
from django.shortcuts import render , get_object_or_404 , redirect
from django.core.paginator import Paginator,EmptyPage,InvalidPage
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.utils.text import slugify

from product.models import product , category
from .forms import SellerProductForm


# Create your views here.
def home(request,c_slug=None):
    c_page=None
    pdts=None
    cat=None
    if c_slug!=None:
      c_page=get_object_or_404(category,slug=c_slug)
      pdts=product.objects.filter(category=c_page,available=True)
    else:
       pdts=product.objects.all().filter(available=True)
    cat=category.objects.all()
    paginator=Paginator(pdts,8)
    try:
        page=int(request.GET.get('page','1'))
    except:
        page=1
    try:
        pro=paginator.page(page)
    except(EmptyPage,InvalidPage):
        pro=paginator.page(paginator.num_pages)
    return render(request,'home.html',{'item':pdts,'ct':cat,'pg':pro,'c_page':c_page})


# def home(requist):
#     pdts=product.objects.all()
#     return render(requist,'home.html',{'item':pdts})

def productdetails(request,c_slug,product_slug):
    try:
        det= product.objects.get(category__slug=c_slug,slug=product_slug)
    except Exception as e:
        raise e
    return render(request,'product_detail.html',{'pr':det})

def searching(request):
    prdt=None
    query=None
    if 'q' in request.GET:
        query=request.GET.get('q')
        prdt=product.objects.all().filter(
            Q(name__icontains=query)
            | Q(desc__icontains=query)
            | Q(brand__icontains=query)
        )
    return render(request,'search.html',{'pr':prdt,'qr':query})


def _generate_unique_product_slug(name, *, exclude_pk=None):
    base_slug = slugify(name) or 'product'
    slug = base_slug
    counter = 1

    qs = product.objects.all()
    if exclude_pk is not None:
        qs = qs.exclude(pk=exclude_pk)

    while qs.filter(slug=slug).exists():
        slug = f'{base_slug}-{counter}'
        counter += 1

    return slug


@login_required
@permission_required('product.view_product', raise_exception=True)
def seller_dashboard(request):
    my_products = product.objects.filter(seller=request.user).order_by('-id')
    return render(request, 'seller/dashboard.html', {'products': my_products})


@login_required
@permission_required('product.add_product', raise_exception=True)
def seller_product_create(request):
    if request.method == 'POST':
        form = SellerProductForm(request.POST, request.FILES)
        if form.is_valid():
            prod = form.save(commit=False)
            prod.seller = request.user
            prod.slug = _generate_unique_product_slug(prod.name)
            prod.save()
            form.save_m2m()
            messages.success(request, 'Product created successfully.')
            return redirect('seller_dashboard')
    else:
        form = SellerProductForm(initial={'available': True})

    return render(request, 'seller/product_form.html', {'form': form, 'title': 'Add Product'})


@login_required
@permission_required('product.change_product', raise_exception=True)
def seller_product_update(request, product_id):
    prod = get_object_or_404(product, id=product_id, seller=request.user)
    old_name = prod.name

    if request.method == 'POST':
        form = SellerProductForm(request.POST, request.FILES, instance=prod)
        if form.is_valid():
            prod = form.save(commit=False)
            if prod.name != old_name:
                prod.slug = _generate_unique_product_slug(prod.name, exclude_pk=prod.pk)
            prod.save()
            form.save_m2m()
            messages.success(request, 'Product updated successfully.')
            return redirect('seller_dashboard')
    else:
        form = SellerProductForm(instance=prod)

    return render(request, 'seller/product_form.html', {'form': form, 'title': 'Edit Product'})


@login_required
@permission_required('product.delete_product', raise_exception=True)
def seller_product_delete(request, product_id):
    prod = get_object_or_404(product, id=product_id, seller=request.user)

    if request.method == 'POST':
        prod.delete()
        messages.success(request, 'Product deleted successfully.')
        return redirect('seller_dashboard')

    return render(request, 'seller/product_confirm_delete.html', {'product': prod})