from django.db import models
from patients.models import Appointment
from users.models import Patients

class Bill(models.Model):
    patient = models.ForeignKey(Patients, on_delete=models.CASCADE)
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Paid', 'Paid')],
        default='Pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_seen = models.BooleanField(default=False) 

    def __str__(self):
        return f"Bill #{self.id} - {self.patient.user.username}"


class Payment(models.Model):
    bill = models.OneToOneField(Bill, on_delete=models.CASCADE)
    payment_method = models.CharField(
        max_length=50,
        choices=[('Cash', 'Cash'), ('UPI', 'UPI'), ('Card', 'Card')]
    )
    paid_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Bill #{self.bill.id}"
