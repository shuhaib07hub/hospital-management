from django.urls import path
from . import views

urlpatterns = [
    path('add/<int:appointment_id>/', views.add_history, name='add_history'),
    path('history/', views.patient_history, name='patient_history'),
]
