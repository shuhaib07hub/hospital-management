from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_dashboard, name='adminpanel_home'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('users/', views.manage_users, name='manage_users'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete_user'),

    path('departments/', views.manage_departments, name='manage_departments'),

    path('appointments/', views.manage_appointments, name='manage_appointments'),
    path(
        'appointments/update/<int:appointment_id>/',
        views.update_appointment_status,
        name='update_appointment_status'
    ),
]
