from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models  
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone

# Create your models here.
def validate_date(value):
    # La date de naissance doit être antérieure à la date du jour
    if value >= timezone.localdate():
        raise ValidationError('La date de naissance doit être antérieure à aujourd\'hui.')

phone_validator = RegexValidator(
    regex=r'^\d{8}$',message='Phone number must be 8 digits .'
)
cin_validator = RegexValidator(
    regex=r'^\d{8}$', message='Le numéro de CIN doit contenir exactement 8 chiffres.'
)

class Specialty(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = 'Specialties'
        ordering = ['name']

    def __str__(self):
        return self.name
class User (AbstractUser):
    pass 

class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
    phone = models.CharField(max_length=8, unique=True, validators=[phone_validator])
    

    specialities = models.ManyToManyField(Specialty, related_name='doctors')


    class Meta:
        verbose_name_plural = 'Doctors'
        verbose_name = 'Doctor'
        
    def __str__(self):
        return f'Dr {self.get_full_name() or self.username}'
    
    
class Patient(User):
    cin = models.CharField(max_length=8, unique=True, validators=[cin_validator])
    phone = models.CharField(max_length=8, unique=True, validators=[phone_validator])
    date_of_birth = models.DateField(null=True, blank=True, validators=[validate_date])
   

    class Meta:
        verbose_name_plural = 'Patients'
        verbose_name = 'Patient'

    def __str__(self):
        return self.get_full_name() or self.username
