from django.db import models
from product.models import *


# Create your models here.
class cartbasic ( models.Model ):
    cart_id = models.CharField ( max_length=250 )
    date = models.DateTimeField ( auto_now_add=True )

    def __str__(self):
        return self.cart_id

class cartdetails(models.Model):

    prodt=models.ForeignKey(product,on_delete=models.CASCADE)
    cart=models.ForeignKey(cartbasic,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    active=models.BooleanField(default=True)

    def __str__(self):
        return self.prodt

