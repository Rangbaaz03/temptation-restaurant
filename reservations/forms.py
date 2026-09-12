from django import forms
from .models import Reservation
from datetime import date

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['name', 'email', 'phone', 'reservation_date', 'reservation_time', 'number_of_guests', 'special_request']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'Your Full Name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'your.email@example.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': '+91 98765 43210',
            }),
            'reservation_date': forms.DateInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'type': 'date',
                'min': date.today().isoformat(),
            }),
            'reservation_time': forms.TimeInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'type': 'time',
            }),
            'number_of_guests': forms.NumberInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'min': '1',
                'max': '20',
                'placeholder': 'e.g. 2, 4, 8',
            }),
            'special_request': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'rows': 3,
                'placeholder': 'Any dietary preferences, anniversary/birthday setup, or seating request...',
            }),
        }

    def clean_reservation_date(self):
        res_date = self.cleaned_data.get('reservation_date')
        if res_date and res_date < date.today():
            raise forms.ValidationError("Reservation date cannot be in the past.")
        return res_date
