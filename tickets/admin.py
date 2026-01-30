# tickets/admin.py - to'g'ri versiya
from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'event', 'ticket_type', 'price', 'total_quantity', 'available_quantity')
    list_filter = ('ticket_type', 'event__category')
    search_fields = ('event__title',)
    raw_id_fields = ('event',)