from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor, Appointment
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home(request):
    doctors = Doctor.objects.all()
    name_query = request.GET.get('doctor_name')
    spec_query = request.GET.get('specialization')
    if name_query:
        doctors = doctors.filter(user__username__icontains=name_query)
    if spec_query:
        doctors = doctors.filter(specialization__icontains=spec_query)
    return render(request, 'home.html', {'doctors': doctors})

def signup_user(request):
    if request.method == "POST":
        un = request.POST.get('username')
        em = request.POST.get('email')
        ps = request.POST.get('password')
        cp = request.POST.get('confirm_password')
        if ps == cp:
            User.objects.create_user(username=un, email=em, password=ps)
            messages.success(request, "Account created! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Passwords do not match!")
    return render(request, 'signup.html')

def login_user(request):
    if request.method == "POST":
        un = request.POST.get('username')
        ps = request.POST.get('password')
        user = authenticate(username=un, password=ps)
        if user is not None:
            login(request, user)
            if Doctor.objects.filter(user=user).exists():
                return redirect('doctor_dashboard')
            else:
                return redirect('patient_dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')

@login_required
def patient_dashboard(request):
    appointments = Appointment.objects.filter(patient=request.user).order_by('-date')
    return render(request, 'patient_dashboard.html', {'appointments': appointments})

@login_required
def doctor_dashboard(request):
    doctor = get_object_or_404(Doctor, user=request.user)
    appointments = Appointment.objects.filter(doctor=doctor).order_by('-date')
    return render(request, 'doctor_dashboard.html', {'appointments': appointments})

@login_required
def update_status(request, app_id, status):
    appointment = get_object_or_404(Appointment, id=app_id)
    appointment.status = status
    appointment.save()
    messages.success(request, f"Appointment status updated to {status}!")
    return redirect('doctor_dashboard')

@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == "POST":
        Appointment.objects.create(
            patient=request.user,
            doctor=doctor,
            date=request.POST.get('date'),
            time_slot=request.POST.get('timeslot'),
            status='Pending'
        )
        messages.success(request, "Booking request sent to Dr. " + doctor.user.username)
        return redirect('patient_dashboard')
    return render(request, 'booking_form.html', {'doctor': doctor})

@login_required
def medical_reports(request):
    return render(request, 'medical_reports.html')

@login_required
def settings_view(request):
    return render(request, 'settings.html')