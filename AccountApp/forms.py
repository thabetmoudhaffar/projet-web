from django import forms
from .models import Doctor, Patient, Specialty


class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ['name']


class DoctorCreateForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Doctor
        fields = ['username', 'first_name', 'last_name', 'email', 'password', 'license_number', 'phone', 'specialities']

    def save(self, commit=True):
        doctor = super().save(commit=False)
        doctor.set_password(self.cleaned_data['password'])
        if commit:
            doctor.save()
            self.save_m2m()
        return doctor


class DoctorUpdateForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['username', 'first_name', 'last_name', 'email', 'license_number', 'phone', 'specialities']


class PatientCreateForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Patient
        fields = ['username', 'first_name', 'last_name', 'email', 'password', 'cin', 'phone', 'date_of_birth']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

    def save(self, commit=True):
        patient = super().save(commit=False)
        patient.set_password(self.cleaned_data['password'])
        if commit:
            patient.save()
        return patient


class PatientUpdateForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['username', 'first_name', 'last_name', 'email', 'cin', 'phone', 'date_of_birth']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }
