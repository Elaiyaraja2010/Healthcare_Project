from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('book/<int:doctor_id>/', views.book_appointment, name='book_appointment'),
    path('doctor-dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('update-status/<int:app_id>/<str:status>/', views.update_status, name='update_status'),
    path('login/', views.login_user, name='login'),
    path('signup/', views.signup_user, name='signup'),
    path('logout/', views.logout_user, name='logout'), 
    path('medical-reports/', views.medical_reports, name='medical_reports'),
    path('settings/', views.settings_view, name='settings'),
]