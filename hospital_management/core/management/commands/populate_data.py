import random
from django.core.management.base import BaseCommand
from faker import Faker
from core.models import Patient, Staff, Appointment, Medical, Billing
from datetime import datetime, timedelta

fake = Faker()

class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write("Deleting old data...")
        self.clean_data()

        self.stdout.write("Creating new data...")
        self.create_patients(10)
        self.create_staff(5)
        self.create_appointments(15)
        self.create_medicals(15)
        self.create_billings(15)

        self.stdout.write(self.style.SUCCESS('Successfully populated the database.'))

    def clean_data(self):
        Patient.objects.all().delete()
        Staff.objects.all().delete()
        Appointment.objects.all().delete()
        Medical.objects.all().delete()
        Billing.objects.all().delete()

    

    def create_patients(self, count):
        for _ in range(count):
            Patient.objects.create(
                full_name=fake.name(),
                dob=fake.date_of_birth(minimum_age=1, maximum_age=90),
                gender=random.choice(['Male', 'Female']),
                contact_number=fake.phone_number(),
                email=fake.email(),
                address=fake.address(),
                medical_history=fake.text(),
            )

    def create_staff(self, count):
        for _ in range(count):
            Staff.objects.create(
                full_name=fake.name(),
                role=random.choice(['Doctor', 'Nurse']),
                department=random.choice(['Cardiology', 'Neurology', 'Pediatrics']),
                contact_number=fake.phone_number(),
                email=fake.email(),
            )

    def create_appointments(self, count):
        patients = list(Patient.objects.all())
        doctors = list(Staff.objects.filter(role='Doctor'))
        for _ in range(count):
            if not patients or not doctors:
                self.stdout.write(self.style.WARNING('Not enough patients or doctors to create appointments.'))
                break
            Appointment.objects.create(
                patient=random.choice(patients),
                doctor=random.choice(doctors),
                appointment_date=fake.date_time_this_year(after_now=True),
                reason=fake.sentence(),
                status=random.choice(['Scheduled', 'Completed', 'Cancelled']),
            )

    def create_medicals(self, count):
        appointments = list(Appointment.objects.all())
        for _ in range(count):
            if not appointments:
                self.stdout.write(self.style.WARNING('No appointments to create medicals for.'))
                break
            appointment = random.choice(appointments)
            Medical.objects.create(
                appointment=appointment,
                description=fake.text(),
                prescription=fake.sentence(),
                follow_up_date=fake.date_between(start_date='today', end_date='+1y'),
            )

    def create_billings(self, count):
        appointments = list(Appointment.objects.all())
        for _ in range(count):
            if not appointments:
                self.stdout.write(self.style.WARNING('No appointments to create billings for.'))
                break
            appointment = random.choice(appointments)
            Billing.objects.create(
                patient=appointment.patient,
                appointment=appointment,
                amount=round(random.uniform(50.0, 500.0), 2),
                status=random.choice(['Paid', 'Unpaid']),
                payment_date=fake.date_between(start_date='-1y', end_date='today') if random.choice([True, False]) else None,
            )