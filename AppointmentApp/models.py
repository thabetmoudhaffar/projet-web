from django.db import models
from AccountApp.models import Doctor, Patient
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator
from django.utils import timezone

# Create your models here.
class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    appointment_date = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(
        help_text='Duration in minutes', default=30,
        validators=[MinValueValidator(20, message='Duration must be at least 20 minutes'),
                    MaxValueValidator(120, message='Duration must be at most 120 minutes')])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment',
                violation_error_message='This doctor already has an appointment at this date and time.')
        ]

    def clean(self):
        # La date doit être dans le futur à la création ou quand elle est modifiée :
        # un rendez-vous passé reste modifiable (ex. ajout de l'ordonnance).
        super().clean()
        if self.appointment_date is None:
            return
        date_changed = True
        if self.pk:
            old = (Appointment.objects.filter(pk=self.pk)
                   .values_list('appointment_date', flat=True).first())
            date_changed = old != self.appointment_date
        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError(
                {'appointment_date': 'La date du rendez-vous doit être postérieure à maintenant.'})

    def __str__(self):
        date = timezone.localtime(self.appointment_date).strftime('%d/%m/%Y %H:%M')
        return f'{self.patient} — {self.doctor} — {date}'
