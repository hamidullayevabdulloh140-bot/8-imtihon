from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'ticket', 'quantity', 'total_price', 'created_at')
    search_fields = ('user__email', 'ticket__event__title')
    list_filter = ('created_at',)
    raw_id_fields = ('user', 'ticket')