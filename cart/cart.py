from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from products.models import Product


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        
        for product in products:
            cart[str(product.id)]['product'] = product
        
        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def add(self, product, quantity=1, override_quantity=False):
        if not product.is_available():
            raise ValidationError(f'商品 "{product.name}" 暂时缺货')
        
        if quantity < 1:
            raise ValidationError('购买数量必须至少为1')
        
        product_id = str(product.id)
        current_quantity = self.cart.get(product_id, {}).get('quantity', 0)
        
        if override_quantity:
            new_quantity = quantity
        else:
            new_quantity = current_quantity + quantity
        
        if new_quantity > product.stock:
            max_allowed = product.stock - current_quantity
            if max_allowed <= 0:
                raise ValidationError(
                    f'库存不足！商品 "{product.name}" 库存仅为 {product.stock} 件，'
                    f'购物车中已有 {current_quantity} 件'
                )
            else:
                raise ValidationError(
                    f'库存不足！商品 "{product.name}" 库存仅为 {product.stock} 件，'
                    f'最多还能添加 {max_allowed} 件'
                )
        
        if product_id not in self.cart:
            self.cart[product_id] = {'quantity': 0, 'price': str(product.price)}
        
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        self.save()

    def save(self):
        self.session.modified = True

    def remove(self, product):
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def clear(self):
        del self.session[settings.CART_SESSION_ID]
        self.save()
