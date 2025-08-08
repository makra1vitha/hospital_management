from django.shortcuts import render, get_object_or_404, redirect
from .models import Patient, Staff, Appointment, Medical, Billing
from .forms import PatientForm, StaffForm, AppointmentForm, MedicalForm, BillingForm

def home(request):
    return render(request, 'core/home.html')

def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'core/patient_list.html', {'patients': patients})

def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'core/patient_form.html', {'form': form})

def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'core/patient_form.html', {'form': form})

def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')
    return render(request, 'core/patient_confirm_delete.html', {'patient': patient})

def staff_list(request):
    staff = Staff.objects.all()
    return render(request, 'core/staff_list.html', {'staff': staff})

def staff_create(request):
    if request.method == 'POST':
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = StaffForm()
    return render(request, 'core/staff_form.html', {'form': form})

def staff_update(request, pk):
    staff = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        form = StaffForm(request.POST, instance=staff)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = StaffForm(instance=staff)
    return render(request, 'core/staff_form.html', {'form': form})

def staff_delete(request, pk):
    staff = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        staff.delete()
        return redirect('staff_list')
    return render(request, 'core/staff_confirm_delete.html', {'staff': staff})

def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'core/appointment_list.html', {'appointments': appointments})

def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'core/appointment_form.html', {'form': form})

def appointment_update(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'core/appointment_form.html', {'form': form})

def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        return redirect('appointment_list')
    return render(request, 'core/appointment_confirm_delete.html', {'appointment': appointment})

def medical_list(request):
    medicals = Medical.objects.all()
    return render(request, 'core/medical_list.html', {'medicals': medicals})

def medical_create(request):
    if request.method == 'POST':
        form = MedicalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('medical_list')
    else:
        form = MedicalForm()
    return render(request, 'core/medical_form.html', {'form': form})

def medical_update(request, pk):
    medical = get_object_or_404(Medical, pk=pk)
    if request.method == 'POST':
        form = MedicalForm(request.POST, instance=medical)
        if form.is_valid():
            form.save()
            return redirect('medical_list')
    else:
        form = MedicalForm(instance=medical)
    return render(request, 'core/medical_form.html', {'form': form})

def medical_delete(request, pk):
    medical = get_object_or_404(Medical, pk=pk)
    if request.method == 'POST':
        medical.delete()
        return redirect('medical_list')
    return render(request, 'core/medical_confirm_delete.html', {'medical': medical})

def billing_list(request):
    billings = Billing.objects.all()
    return render(request, 'core/billing_list.html', {'billings': billings})

def billing_create(request):
    if request.method == 'POST':
        form = BillingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('billing_list')
    else:
        form = BillingForm()
    return render(request, 'core/billing_form.html', {'form': form})

def billing_update(request, pk):
    billing = get_object_or_404(Billing, pk=pk)
    if request.method == 'POST':
        form = BillingForm(request.POST, instance=billing)
        if form.is_valid():
            form.save()
            return redirect('billing_list')
    else:
        form = BillingForm(instance=billing)
    return render(request, 'core/billing_form.html', {'form': form})

def billing_delete(request, pk):
    billing = get_object_or_404(Billing, pk=pk)
    if request.method == 'POST':
        billing.delete()
        return redirect('billing_list')
    return render(request, 'core/billing_confirm_delete.html', {'billing': billing})
