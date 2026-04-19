from django.db import models
from django.conf import settings
from django.template.defaultfilters import slugify
from django.urls import reverse

# Create your models here.

class category(models.Model):
    name=models.CharField(max_length=200,unique=True)
    slug=models.SlugField(max_length=200,unique=True)

    class Meta:
        ordering=('name',)
        verbose_name='category'
        verbose_name_plural='categories'

    def get_url(self):
        return reverse('pr_cart',args=[self.slug])

    def __str__(self):
        return '{}'.format(self.name)

class product(models.Model):
    name=models.CharField(max_length=200,unique=True)
    slug=models.SlugField(max_length=200,unique=True)
    image=models.ImageField(upload_to='product')
    desc=models.TextField()
    stock=models.IntegerField()
    available=models.BooleanField()
    price=models.IntegerField()
    category=models.ForeignKey(category,on_delete=models.CASCADE)
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
    )
    brand=models.CharField(max_length=100, blank=True, help_text="Watch brand, e.g., Titan, Rolex")
    movement=models.CharField(max_length=50, choices=[('quartz', 'Quartz'), ('automatic', 'Automatic'), ('manual', 'Manual'), ('smart', 'Smart')], blank=True, help_text="Movement type")
    strap=models.CharField(max_length=50, blank=True, help_text="Strap material, e.g., Leather, Metal")
    case_size=models.CharField(max_length=20, blank=True, help_text="Case size, e.g., 40mm")

    def get_url(self):
     return reverse('details',args=[self.category.slug,self.slug])
    def __str__(self):
      return '{}'.format ( self.name )


        










