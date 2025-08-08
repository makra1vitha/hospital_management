from django import forms
from .models import Patient, Staff, Appointment, Medical, Billing

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = '__all__'

class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = '__all__'

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'

class MedicalForm(forms.ModelForm):
    class Meta:
        model = Medical
        fields = '__all__'

class BillingForm(forms.ModelForm):
    class Meta:
        model = Billing
        fields = '__all__'
