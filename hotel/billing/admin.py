from django.contrib import admin

from .models import Payment, ServiceCharge


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('payment_id', 'reservation', 'amount', 'payment_date')
    search_fields = ('reservation__reservation_id',)
    list_filter = ('payment_date',)


@admin.register(ServiceCharge)
class ServiceChargeAdmin(admin.ModelAdmin):
    list_display = ('charge_id', 'reservation', 'department', 'amount')
    search_fields = ('description', 'reservation__reservation_id')
    list_filter = ('department',)
