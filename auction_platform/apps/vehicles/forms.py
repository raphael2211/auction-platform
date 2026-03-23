from django import forms
from .models import Vehicle

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['make', 'model', 'year', 'vin', 'mileage', 'car_type', 'condition_report', 'specifications', 'ownership_history', 'service_records', 'inspection_report', 'provenance_documents']
        widgets = {
            'specifications': forms.Textarea(attrs={'rows': 3}),
        }