from datetime import timedelta
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
import tempfile

from AccountApp.models import Doctor, Patient, Specialty
from .models import Appointment


class AppointmentCRUDTests(TestCase):
    def setUp(self):
        specialty = Specialty.objects.create(name='General')
        self.doctor = Doctor.objects.create_user(
            username='doc1',
            password='pw',
            license_number='654321',
            phone='11112222',
        )
        self.doctor.specialities.add(specialty)
        self.patient = Patient.objects.create_user(
            username='pat1',
            password='pw',
            cin='88776655',
            phone='33334444',
        )

    def test_appointment_crud(self):
        future_dt = (timezone.now() + timedelta(days=2)).replace(second=0, microsecond=0)
        future_str = timezone.localtime(future_dt).strftime('%Y-%m-%dT%H:%M')

        with tempfile.TemporaryDirectory() as media_dir:
            with override_settings(MEDIA_ROOT=media_dir):
                pdf_file = SimpleUploadedFile('rx.pdf', b'%PDF-1.4 test', content_type='application/pdf')
                # Create
                res = self.client.post(reverse('appointment_create'), {
                    'doctor': self.doctor.pk,
                    'patient': self.patient.pk,
                    'appointment_date': future_str,
                    'duration_minutes': 30,
                    'reason': 'Annual checkup',
                    'status': Appointment.Status.PENDING,
                    'prescription': pdf_file,
                })
                self.assertRedirects(res, reverse('appointment_list'))
                appointment = Appointment.objects.get(reason='Annual checkup')
                self.assertTrue(appointment.prescription.name.endswith('.pdf'))

                # List & Detail
                self.assertContains(self.client.get(reverse('appointment_list')), 'doc1')
                self.assertContains(self.client.get(reverse('appointment_detail', args=[appointment.pk])), 'Annual checkup')

                # Update
                res = self.client.post(reverse('appointment_update', args=[appointment.pk]), {
                    'doctor': self.doctor.pk,
                    'patient': self.patient.pk,
                    'appointment_date': future_str,
                    'duration_minutes': 45,
                    'reason': 'Follow-up checkup',
                    'status': Appointment.Status.CONFIRMED,
                })
                self.assertRedirects(res, reverse('appointment_list'))
                appointment.refresh_from_db()
                self.assertEqual(appointment.duration_minutes, 45)
                self.assertEqual(appointment.status, Appointment.Status.CONFIRMED)
                self.assertEqual(appointment.reason, 'Follow-up checkup')

                # Delete
                res = self.client.post(reverse('appointment_delete', args=[appointment.pk]))
                self.assertRedirects(res, reverse('appointment_list'))
                self.assertFalse(Appointment.objects.filter(pk=appointment.pk).exists())
