from django import forms

from .models import product


class SellerProductForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'form-check-input')
            else:
                field.widget.attrs.setdefault('class', 'form-control')

    class Meta:
        model = product
        fields = [
            'name',
            'image',
            'desc',
            'stock',
            'available',
            'price',
            'category',
            'brand',
            'movement',
            'strap',
            'case_size',
        ]
