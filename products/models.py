from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField('分类名称', max_length=100)
    slug = models.SlugField('URL标识', unique=True)
    description = models.TextField('分类描述', blank=True)
    created_at = models.DateTimeField('创建时间', default=timezone.now)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = '商品分类'
        verbose_name_plural = '商品分类'

    def __str__(self):
        return self.name


class Product(models.Model):
    STATUS_CHOICES = (
        ('draft', '草稿'),
        ('published', '上架'),
        ('unpublished', '下架'),
    )

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name='所属分类')
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products', verbose_name='卖家')
    name = models.CharField('商品名称', max_length=200)
    slug = models.SlugField('URL标识', unique_for_date='created_at')
    description = models.TextField('商品描述')
    price = models.DecimalField('价格', max_digits=10, decimal_places=2)
    stock = models.IntegerField('库存数量', default=0)
    image = models.ImageField('商品图片', upload_to='products/%Y/%m/%d', blank=True)
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField('创建时间', default=timezone.now)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    views = models.IntegerField('浏览次数', default=0)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '商品'
        verbose_name_plural = '商品'

    def __str__(self):
        return self.name

    def is_available(self):
        return self.status == 'published' and self.stock > 0
