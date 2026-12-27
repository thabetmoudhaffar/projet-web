from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import AppointmentForm
from .models import Appointment


class AppointmentListView(ListView):
    model = Appointment
    template_name = 'appointment/appointment_list.html'
    context_object_name = 'appointments'
    queryset = Appointment.objects.select_related('doctor', 'patient')


class AppointmentDetailView(DetailView):
    model = Appointment
    template_name = 'appointment/appointment_detail.html'
    context_object_name = 'appointment'
    queryset = Appointment.objects.select_related('doctor', 'patient')


class AppointmentCreateView(CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointment/appointment_form.html'
    success_url = reverse_lazy('appointment_list')


class AppointmentUpdateView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointment/appointment_form.html'
    success_url = reverse_lazy('appointment_list')


class AppointmentDeleteView(DeleteView):
    model = Appointment
    template_name = 'appointment/appointment_confirm_delete.html'
    success_url = reverse_lazy('appointment_list')
