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

    @property
    def subtotal(self):
        try:
            return int(self.prodt.price) * int(self.quantity)
        except Exception:
            return 0

    def __str__(self):
        # Return a readable string for the cart item (product name)
        try:
            return str(self.prodt)
        except Exception:
            # Fallback to id if product is missing
            return f"CartItem-{self.id}"

