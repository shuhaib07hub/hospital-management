from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from users.models import Users
from patients.models import Appointment
from .models import Department


def is_admin(user):
    return user.is_superuser


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    users_count = Users.objects.count()
    doctors_count = Users.objects.filter(is_doctor=True).count()
    patients_count = Users.objects.filter(is_doctor=False, is_staff=False).count()
    appointments_count = Appointment.objects.count()

    context = {
        'users_count': users_count,
        'doctors_count': doctors_count,
        'patients_count': patients_count,
        'appointments_count': appointments_count,
    }
    return render(request, 'adminpanel/dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def manage_users(request):
    users = Users.objects.all()
    return render(request, 'adminpanel/manage_users.html', {'users': users})


@login_required
@user_passes_test(is_admin)
def delete_user(request, user_id):
    Users.objects.get(id=user_id).delete()
    return redirect('manage_users')


@login_required
@user_passes_test(is_admin)
def manage_departments(request):
    if request.method == 'POST':
        name = request.POST['name']
        Department.objects.create(name=name)
        return redirect('manage_departments')

    departments = Department.objects.all()
    return render(request, 'adminpanel/departments.html', {'departments': departments})


@login_required
@user_passes_test(is_admin)
def manage_appointments(request):
    appointments = Appointment.objects.all()
    return render(request, 'adminpanel/appointments.html', {'appointments': appointments})


@login_required
@user_passes_test(is_admin)
def update_appointment_status(request, appointment_id):
    appointment = Appointment.objects.get(id=appointment_id)
    appointment.status_id = request.POST['status']
    appointment.save()
    return redirect('manage_appointments')
