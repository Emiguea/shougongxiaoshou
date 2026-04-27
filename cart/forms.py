from django import forms
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _


class CartAddProductForm(forms.Form):
    quantity = forms.IntegerField(
        label=_('数量'),
        initial=1,
        validators=[MinValueValidator(1)],
        widget=forms.NumberInput(attrs={
            'class': 'form-control text-center',
            'min': '1'
        })
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )

    def __init__(self, *args, **kwargs):
        self.product = kwargs.pop('product', None)
        self.cart = kwargs.pop('cart', None)
        super().__init__(*args, **kwargs)

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        
        if self.product:
            if not self.product.is_available():
                raise forms.ValidationError(_('该商品暂时缺货'))
            
            cart_quantity = 0
            if self.cart and str(self.product.id) in self.cart.cart:
                cart_quantity = self.cart.cart[str(self.product.id)]['quantity']
            
            is_override = self.cleaned_data.get('override', False)
            if is_override:
                total_quantity = quantity
            else:
                total_quantity = cart_quantity + quantity
            
            if total_quantity > self.product.stock:
                if cart_quantity > 0:
                    raise forms.ValidationError(
                        _('库存不足！该商品库存为 %(stock)s 件，购物车中已有 %(cart)s 件，最多还能添加 %(max_add)s 件') % {
                            'stock': self.product.stock,
                            'cart': cart_quantity,
                            'max_add': self.product.stock - cart_quantity
                        }
                    )
                else:
                    raise forms.ValidationError(
                        _('库存不足！该商品库存仅为 %(stock)s 件') % {
                            'stock': self.product.stock
                        }
                    )
        
        return quantity
