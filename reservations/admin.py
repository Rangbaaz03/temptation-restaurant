from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'reservation_date', 'reservation_time', 'number_of_guests', 'status', 'created_at')
    list_filter = ('status', 'reservation_date', 'number_of_guests')
    search_fields = ('name', 'email', 'phone')
    list_editable = ('status',)
    actions = ['mark_confirmed', 'mark_cancelled']

    @admin.action(description='Confirm selected reservations')
    def mark_confirmed(self, request, queryset):
        queryset.update(status='Confirmed')

    @admin.action(description='Cancel selected reservations')
    def mark_cancelled(self, request, queryset):
        queryset.update(status='Cancelled')
