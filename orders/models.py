from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from products.models import Product


class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', '待支付'),
        ('paid', '已支付'),
        ('shipped', '已发货'),
        ('delivered', '已收货'),
        ('cancelled', '已取消'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='用户')
    order_number = models.CharField('订单号', max_length=20, unique=True)
    first_name = models.CharField('姓名', max_length=50)
    last_name = models.CharField('姓氏', max_length=50)
    email = models.EmailField('邮箱')
    phone = models.CharField('电话', max_length=20)
    address = models.CharField('地址', max_length=250)
    postal_code = models.CharField('邮编', max_length=20)
    city = models.CharField('城市', max_length=100)
    province = models.CharField('省份', max_length=100)
    total_amount = models.DecimalField('总金额', max_digits=10, decimal_places=2)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField('创建时间', default=timezone.now)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    paid_at = models.DateTimeField('支付时间', null=True, blank=True)
    shipped_at = models.DateTimeField('发货时间', null=True, blank=True)
    delivered_at = models.DateTimeField('收货时间', null=True, blank=True)
    note = models.TextField('备注', blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '订单'
        verbose_name_plural = '订单'

    def __str__(self):
        return self.order_number

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='订单')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items', verbose_name='商品')
    price = models.DecimalField('单价', max_digits=10, decimal_places=2)
    quantity = models.IntegerField('数量', default=1)

    class Meta:
        verbose_name = '订单项'
        verbose_name_plural = '订单项'

    def __str__(self):
        return str(self.id)

    def get_cost(self):
        return self.price * self.quantity
