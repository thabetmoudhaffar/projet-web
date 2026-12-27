from django.contrib import admin
from django.utils import timezone
from .models import Appointment


class AppointmentInline(admin.StackedInline):
    """Historique des rendez-vous, affiché dans la fiche d'un patient."""
    model = Appointment
    extra = 0
    fields = ('doctor', 'appointment_date', 'status', 'reason', 'prescription')
    show_change_link = True

class FilterByDate(admin.SimpleListFilter):
    title = 'Appointment Date'
    parameter_name = 'appointment_date'
    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('past', 'Past'),
            ('upcoming', 'Upcoming'),
        )

def queryset(self, request, queryset):
    if self.value() == 'today':
        today = timezone.now().date()
        return queryset.filter(Appointment_date__date=today)
    elif self.value() == 'past' :
        today = timezone.now().date()
        return queryset.filter(appointment_date__date__lt=today)
    elif self.value() == 'upcoming':
        today = timezone.now().date()
        return queryset.filter(Appointment_date__date__gt=today)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'doctor',
        'patient',
        'appointment_date',
        'status',
    )
    list_filter = (
        'appointment_date',
    )
    search_fields = (
        'doctor__username',
        'patient__username',
    )
    ordering = ('id',)
    list_per_page = 5

@admin.action(description='change status to confirmed')
def change_status(self, request, queryset):
    nb = queryset.update(status='Confirmed')
    self.message_user(request, f"{nb} appointment(s) status update to Confirmed ")