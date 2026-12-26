from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='home'),
    path('register/', views.pharmacy_register, name='pharmacy_register'),
    path('complete-profile/', views.pharmacy_complete_profile, name='pharmacy_complete_profile'),
    path('login/', views.pharmacy_login, name='pharmacy_login'),
    path('logout/', views.pharmacy_logout, name='pharmacy_logout'),
    path('dispense/', views.pharmacy_dispense, name='pharmacy_dispense'),
    path('history/', views.pharmacy_history, name='pharmacy_history'),
    path('profile/', views.pharmacy_profile, name='pharmacy_profile'),
    path('ajax/patient-lookup/', views.ajax_patient_lookup, name='ajax_patient_lookup'),
]