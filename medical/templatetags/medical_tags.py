from django import template
from medical.models import MedicalHistory

register = template.Library()

@register.filter
def has_medical_history(appointment):
    return MedicalHistory.objects.filter(appointment=appointment).exists()
