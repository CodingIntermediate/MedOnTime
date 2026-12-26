from django.urls import path
from . import views

urlpatterns = [
    # Landing Page
    path('', views.landing_page, name='home'),
    
    # Auth Routes
    path('register/', views.register_patient, name='register'),
    path('login/', views.patient_login, name='login'),
    path('logout/', views.patient_logout, name='logout'),
    
    # Dashboard & Medicine Details
    path('dashboard/', views.dashboard, name='dashboard'),
    path('medicine/<int:record_id>/', views.medicine_details, name='medicine_details'),
    
    # Categories
    path('categories/', views.category_list, name='category_list'),
    path('categories/<int:category_id>/', views.category_details, name='category_details'),
    
    # Actions & History
    path('medicine-intake/<int:schedule_id>/', views.update_intake_status, name='update_intake_status'),
    path('medicine-history/', views.medicine_history, name='medicine_history'),
    
    # Profile
    path('profile/', views.patient_profile, name='patient_profile'),
]