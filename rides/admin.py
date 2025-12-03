from django.contrib import admin
from .models import Ride, Vehicle, Payment

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('driver', 'model', 'plate')
    search_fields = ('driver__username', 'model', 'plate')
    readonly_fields = ('driver',)

@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ('id', 'rider', 'driver', 'status', 'price', 'requested_at')
    list_filter = ('status', 'requested_at')
    search_fields = ('rider__username', 'driver__username', 'origin_address', 'dest_address')
    readonly_fields = ('requested_at', 'accepted_at', 'started_at', 'completed_at', 'price')
    
    fieldsets = (
        ('Participants', {
            'fields': ('rider', 'driver')
        }),
        ('Route', {
            'fields': (
                ('origin_lat', 'origin_lng'),
                'origin_address',
                ('dest_lat', 'dest_lng'),
                'dest_address',
            )
        }),
        ('Status & Payment', {
            'fields': ('status', 'price')
        }),
        ('Timestamps', {
            'fields': ('requested_at', 'accepted_at', 'started_at', 'completed_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'ride', 'amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('ride__id',)
    readonly_fields = ('ride', 'created_at')
