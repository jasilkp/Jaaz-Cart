from django.db.models import Q
from django.shortcuts import render , get_object_or_404
from product.models import product , category
from django.core.paginator import Paginator,EmptyPage,InvalidPage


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
        prdt=product.objects.all().filter(Q(name__contains=query)|(Q(desc__contains=query)))
    return render(request,'search.html',{'pr':prdt,'qr':query})