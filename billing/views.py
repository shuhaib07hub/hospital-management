from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Bill, Payment
from medical.models import MedicalHistory


# -------------------------------------------------
# PATIENT BILL LIST
# -------------------------------------------------
@login_required
def patient_bills(request):
    patient = request.user.patients

    bills = Bill.objects.filter(patient=patient).order_by('-created_at')

    return render(request, 'billing/patient_bills.html', {
        'bills': bills
    })


# -------------------------------------------------
# PAY BILL
# -------------------------------------------------
@login_required
def pay_bill(request, bill_id):
    bill = get_object_or_404(
        Bill,
        id=bill_id,
        patient=request.user.patients
    )

    # Prevent double payment
    if bill.status == 'Paid':
        messages.info(request, 'This bill is already paid.')
        return redirect('patient_bills')

    if request.method == 'POST':
        Payment.objects.create(
            bill=bill,
            payment_method=request.POST.get('payment_method')
        )

        bill.status = 'Paid'
        bill.save()

        messages.success(request, 'Payment successful!')
        return redirect('bill_receipt', bill_id=bill.id)

    return render(request, 'billing/pay_bill.html', {
        'bill': bill
    })


# -------------------------------------------------
# BILL RECEIPT
# -------------------------------------------------
@login_required
def bill_receipt(request, bill_id):
    bill = get_object_or_404(
        Bill,
        id=bill_id,
        patient=request.user.patients
    )

    medical = MedicalHistory.objects.filter(
        appointment=bill.appointment
    ).first()

    return render(request, 'billing/receipt.html', {
        'bill': bill,
        'medical': medical
    })
