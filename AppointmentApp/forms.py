from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    appointment_date = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local'},
            format='%Y-%m-%dT%H:%M',
        ),
        input_formats=['%Y-%m-%dT%H:%M', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M'],
    )

    class Meta:
        model = Appointment
        fields = [
            'doctor',
            'patient',
            'appointment_date',
            'duration_minutes',
            'reason',
            'status',
            'prescription',
        ]
