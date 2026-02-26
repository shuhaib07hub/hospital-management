from django.urls import path
from . import views

urlpatterns = [
    path('', views.patient_bills, name='patient_bills'),
    path('pay/<int:bill_id>/', views.pay_bill, name='pay_bill'),
    path('receipt/<int:bill_id>/', views.bill_receipt, name='bill_receipt'),  
]

