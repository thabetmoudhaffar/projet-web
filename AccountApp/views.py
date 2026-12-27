from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import (
    DoctorCreateForm,
    DoctorUpdateForm,
    PatientCreateForm,
    PatientUpdateForm,
    SpecialtyForm,
)
from .models import Doctor, Patient, Specialty


def welcome(request):
    name = "3A10"
    return render(request, 'account/welcome.html', {'n': name})


# --- Specialty CRUD ---
class SpecialtyListView(ListView):
    model = Specialty
    template_name = 'speciality/specialty_list.html'
    context_object_name = 'specialties'


class SpecialtyCreateView(CreateView):
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'speciality/specialty_form.html'
    success_url = reverse_lazy('specialty_list')


class SpecialtyUpdateView(UpdateView):
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'speciality/specialty_form.html'
    success_url = reverse_lazy('specialty_list')


class SpecialtyDeleteView(DeleteView):
    model = Specialty
    template_name = 'speciality/specialty_confirm_delete.html'
    success_url = reverse_lazy('specialty_list')


# --- Doctor CRUD ---
class DoctorListView(ListView):
    model = Doctor
    template_name = 'account/doctor_list.html'
    context_object_name = 'doctors'
    queryset = Doctor.objects.prefetch_related('specialities')


class DoctorDetailView(DetailView):
    model = Doctor
    template_name = 'account/doctor_detail.html'
    context_object_name = 'doctor'
    queryset = Doctor.objects.prefetch_related('specialities')


class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorCreateForm
    template_name = 'account/doctor_form.html'
    success_url = reverse_lazy('doctor_list')


class DoctorUpdateView(UpdateView):
    model = Doctor
    form_class = DoctorUpdateForm
    template_name = 'account/doctor_form.html'
    success_url = reverse_lazy('doctor_list')


class DoctorDeleteView(DeleteView):
    model = Doctor
    template_name = 'account/doctor_confirm_delete.html'
    success_url = reverse_lazy('doctor_list')


# --- Patient CRUD ---
class PatientListView(ListView):
    model = Patient
    template_name = 'account/patient_list.html'
    context_object_name = 'patients'


class PatientDetailView(DetailView):
    model = Patient
    template_name = 'account/patient_detail.html'
    context_object_name = 'patient'


class PatientCreateView(CreateView):
    model = Patient
    form_class = PatientCreateForm
    template_name = 'account/patient_form.html'
    success_url = reverse_lazy('patient_list')


class PatientUpdateView(UpdateView):
    model = Patient
    form_class = PatientUpdateForm
    template_name = 'account/patient_form.html'
    success_url = reverse_lazy('patient_list')


class PatientDeleteView(DeleteView):
    model = Patient
    template_name = 'account/patient_confirm_delete.html'
    success_url = reverse_lazy('patient_list')
