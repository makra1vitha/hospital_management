from django.urls import path
from . import views

urlpatterns = [
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/create/', views.patient_create, name='patient_create'),
    path('patients/<int:pk>/update/', views.patient_update, name='patient_update'),
    path('patients/<int:pk>/delete/', views.patient_delete, name='patient_delete'),

    path('staff/', views.staff_list, name='staff_list'),
    path('staff/create/', views.staff_create, name='staff_create'),
    path('staff/<int:pk>/update/', views.staff_update, name='staff_update'),
    path('staff/<int:pk>/delete/', views.staff_delete, name='staff_delete'),

    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/create/', views.appointment_create, name='appointment_create'),
    path('appointments/<int:pk>/update/', views.appointment_update, name='appointment_update'),
    path('appointments/<int:pk>/delete/', views.appointment_delete, name='appointment_delete'),

    path('medicals/', views.medical_list, name='medical_list'),
    path('medicals/create/', views.medical_create, name='medical_create'),
    path('medicals/<int:pk>/update/', views.medical_update, name='medical_update'),
    path('medicals/<int:pk>/delete/', views.medical_delete, name='medical_delete'),

    path('billings/', views.billing_list, name='billing_list'),
    path('billings/create/', views.billing_create, name='billing_create'),
    path('billings/<int:pk>/update/', views.billing_update, name='billing_update'),
    path('billings/<int:pk>/delete/', views.billing_delete, name='billing_delete'),
]
