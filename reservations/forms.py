from datetime import date, datetime
from django import forms
from core.validators import validate_person_name, validate_phone_number
from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['name', 'email', 'phone', 'reservation_date', 'reservation_time', 'number_of_guests', 'special_request']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'Your Full Name',
                'minlength': '2',
                'maxlength': '120',
                'pattern': r"[A-Za-z][A-Za-z\s.'-]{1,119}",
                'title': 'Enter your full name using letters only',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'your.email@example.com',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'type': 'tel',
                'inputmode': 'tel',
                'maxlength': '15',
                'placeholder': '10-digit mobile (e.g. 9876543210)',
                'pattern': r'(?:\+91[\-\s]?)?[6-9]\d{4}[\-\s]?\d{5}',
                'title': 'Enter a valid 10-digit Indian mobile number starting with 6-9',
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
                'step': '1',
                'inputmode': 'numeric',
                'placeholder': 'e.g. 2, 4, 8',
            }),
            'special_request': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'rows': 3,
                'placeholder': 'Any dietary preferences, anniversary/birthday setup, or seating request...',
            }),
        }

    def clean_name(self):
        return validate_person_name(self.cleaned_data.get('name'), "Full Name")

    def clean_phone(self):
        return validate_phone_number(self.cleaned_data.get('phone'))

    def clean_number_of_guests(self):
        guests = self.cleaned_data.get('number_of_guests')
        if guests is None or guests < 1 or guests > 20:
            raise forms.ValidationError("Number of guests must be between 1 and 20.")
        return guests

    def clean_reservation_date(self):
        res_date = self.cleaned_data.get('reservation_date')
        if res_date and res_date < date.today():
            raise forms.ValidationError("Reservation date cannot be in the past.")
        return res_date

    def clean(self):
        cleaned_data = super().clean()
        res_date = cleaned_data.get('reservation_date')
        res_time = cleaned_data.get('reservation_time')
        if res_date == date.today() and res_time and res_time < datetime.now().time():
            self.add_error('reservation_time', "Reservation time cannot be in the past for today.")
        return cleaned_data
