from datetime import date
from django.test import TestCase
from django.urls import reverse

from .models import Doctor, Patient, Specialty


class SpecialtyCRUDTests(TestCase):
    def test_specialty_crud(self):
        # Create
        res = self.client.post(reverse('specialty_create'), {'name': 'Cardiology'})
        self.assertRedirects(res, reverse('specialty_list'))
        specialty = Specialty.objects.get(name='Cardiology')

        # List
        res = self.client.get(reverse('specialty_list'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Cardiology')

        # Update
        res = self.client.post(reverse('specialty_update', args=[specialty.pk]), {'name': 'Dermatology'})
        self.assertRedirects(res, reverse('specialty_list'))
        specialty.refresh_from_db()
        self.assertEqual(specialty.name, 'Dermatology')

        # Delete
        res = self.client.post(reverse('specialty_delete', args=[specialty.pk]))
        self.assertRedirects(res, reverse('specialty_list'))
        self.assertFalse(Specialty.objects.filter(pk=specialty.pk).exists())


class DoctorCRUDTests(TestCase):
    def setUp(self):
        self.specialty = Specialty.objects.create(name='Pediatrics')

    def test_doctor_crud(self):
        # Create
        res = self.client.post(reverse('doctor_create'), {
            'username': 'dr_house',
            'first_name': 'Gregory',
            'last_name': 'House',
            'email': 'house@example.com',
            'password': 'StrongPassword123!',
            'license_number': '123456',
            'phone': '12345678',
            'specialities': [self.specialty.pk],
        })
        self.assertRedirects(res, reverse('doctor_list'))
        doctor = Doctor.objects.get(username='dr_house')
        self.assertTrue(doctor.check_password('StrongPassword123!'))

        # List & Detail
        self.assertContains(self.client.get(reverse('doctor_list')), 'dr_house')
        self.assertContains(self.client.get(reverse('doctor_detail', args=[doctor.pk])), '123456')

        # Update
        res = self.client.post(reverse('doctor_update', args=[doctor.pk]), {
            'username': 'dr_house',
            'first_name': 'Greg',
            'last_name': 'House',
            'email': 'house2@example.com',
            'license_number': '123456',
            'phone': '87654321',
            'specialities': [self.specialty.pk],
        })
        self.assertRedirects(res, reverse('doctor_list'))
        doctor.refresh_from_db()
        self.assertEqual(doctor.first_name, 'Greg')
        self.assertEqual(doctor.phone, '87654321')

        # Delete
        res = self.client.post(reverse('doctor_delete', args=[doctor.pk]))
        self.assertRedirects(res, reverse('doctor_list'))
        self.assertFalse(Doctor.objects.filter(pk=doctor.pk).exists())


class PatientCRUDTests(TestCase):
    def test_patient_crud(self):
        # Create
        res = self.client.post(reverse('patient_create'), {
            'username': 'patient1',
            'first_name': 'Ali',
            'last_name': 'Ben',
            'email': 'ali@example.com',
            'password': 'StrongPassword123!',
            'cin': '11223344',
            'phone': '22334455',
            'date_of_birth': date(1995, 5, 10).isoformat(),
        })
        self.assertRedirects(res, reverse('patient_list'))
        patient = Patient.objects.get(username='patient1')
        self.assertTrue(patient.check_password('StrongPassword123!'))

        # List & Detail
        self.assertContains(self.client.get(reverse('patient_list')), '11223344')
        self.assertContains(self.client.get(reverse('patient_detail', args=[patient.pk])), '22334455')

        # Update
        res = self.client.post(reverse('patient_update', args=[patient.pk]), {
            'username': 'patient1',
            'first_name': 'Ali',
            'last_name': 'Salah',
            'email': 'ali@example.com',
            'cin': '11223344',
            'phone': '99887766',
            'date_of_birth': date(1995, 5, 10).isoformat(),
        })
        self.assertRedirects(res, reverse('patient_list'))
        patient.refresh_from_db()
        self.assertEqual(patient.last_name, 'Salah')
        self.assertEqual(patient.phone, '99887766')

        # Delete
        res = self.client.post(reverse('patient_delete', args=[patient.pk]))
        self.assertRedirects(res, reverse('patient_list'))
        self.assertFalse(Patient.objects.filter(pk=patient.pk).exists())
