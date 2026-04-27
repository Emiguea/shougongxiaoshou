from django.contrib import admin
from django.utils import timezone
from django.utils.safestring import mark_safe
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'order_number', 'user', 'first_name', 'last_name',
        'total_amount', 'status', 'created_at'
    ]
    list_filter = ['status', 'created_at', 'updated_at']
    search_fields = ['order_number', 'first_name', 'last_name', 'email', 'phone']
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
    readonly_fields = [
        'order_number', 'user', 'total_amount',
        'created_at', 'updated_at', 'paid_at', 'shipped_at', 'delivered_at'
    ]

    fieldsets = (
        ('订单信息', {
            'fields': ('order_number', 'user', 'status', 'total_amount')
        }),
        ('收货信息', {
            'fields': (
                'first_name', 'last_name', 'email', 'phone',
                'address', 'postal_code', 'city', 'province'
            )
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at', 'paid_at', 'shipped_at', 'delivered_at')
        }),
        ('其他信息', {
            'fields': ('note',)
        }),
    )

    actions = ['mark_as_paid', 'mark_as_shipped', 'mark_as_delivered']

    def mark_as_paid(self, request, queryset):
        for order in queryset:
            if order.status == 'pending':
                order.status = 'paid'
                order.paid_at = timezone.now()
                order.save()
        self.message_user(request, '已将选中订单标记为已支付')
    mark_as_paid.short_description = '标记为已支付'

    def mark_as_shipped(self, request, queryset):
        for order in queryset:
            if order.status == 'paid':
                order.status = 'shipped'
                order.shipped_at = timezone.now()
                order.save()
        self.message_user(request, '已将选中订单标记为已发货')
    mark_as_shipped.short_description = '标记为已发货'

    def mark_as_delivered(self, request, queryset):
        for order in queryset:
            if order.status == 'shipped':
                order.status = 'delivered'
                order.delivered_at = timezone.now()
                order.save()
        self.message_user(request, '已将选中订单标记为已收货')
    mark_as_delivered.short_description = '标记为已收货'
