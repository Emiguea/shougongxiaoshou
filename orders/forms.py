from django import forms
from .models import Order


class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'first_name', 'last_name', 'email', 'phone',
            'address', 'postal_code', 'city', 'province', 'note'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入名字'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入姓氏'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': '请输入邮箱'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入手机号'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入详细地址'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入邮编'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入城市'}),
            'province': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入省份'}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '订单备注（选填）'}),
        }
        labels = {
            'first_name': '名字',
            'last_name': '姓氏',
            'email': '邮箱',
            'phone': '电话',
            'address': '详细地址',
            'postal_code': '邮编',
            'city': '城市',
            'province': '省份',
            'note': '备注',
        }
