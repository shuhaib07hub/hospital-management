from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import MedicalHistory
from patients.models import Appointment
from billing.models import Bill


@login_required
def add_history(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # Prevent duplicate history
    if MedicalHistory.objects.filter(appointment=appointment).exists():
        return redirect('view_appointments')

    if request.method == 'POST':
        diagnosis = request.POST.get('diagnosis')
        prescription = request.POST.get('prescription')
        notes = request.POST.get('notes')

        # Save medical history
        MedicalHistory.objects.create(
            patient=appointment.patient,
            doctor=appointment.doctor,
            appointment=appointment,
            diagnosis=diagnosis,
            prescription=prescription,
            notes=notes
        )

        # Auto-create bill
        Bill.objects.create(
            patient=appointment.patient,
            appointment=appointment,
            amount=800.00,
            status='Pending'
        )

        return redirect('view_appointments')

    return render(request, 'medical/add_history.html', {
        'appointment': appointment
    })


@login_required
def patient_history(request):
    histories = MedicalHistory.objects.filter(
        patient=request.user.patients
    ).order_by('-created_at')

    return render(request, 'medical/patient_history.html', {
        'histories': histories
    })
