from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator


class CartAddProductForm(forms.Form):
    quantity = forms.IntegerField(
        label='数量',
        initial=1,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(99)
        ]
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )
