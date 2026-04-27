from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Profile(models.Model):
    USER_TYPE_CHOICES = (
        ('buyer', '买家'),
        ('seller', '卖家'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='用户')
    user_type = models.CharField('用户类型', max_length=20, choices=USER_TYPE_CHOICES, default='buyer')
    phone = models.CharField('电话', max_length=20, blank=True)
    address = models.CharField('地址', max_length=250, blank=True)
    avatar = models.ImageField('头像', upload_to='avatars/%Y/%m/%d', blank=True, default='avatars/default.png')
    created_at = models.DateTimeField('创建时间', default=timezone.now)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        verbose_name = '用户资料'
        verbose_name_plural = '用户资料'

    def __str__(self):
        return f'{self.user.username}的资料'

    def is_seller(self):
        return self.user_type == 'seller'
