from django import forms
from core.validators import validate_person_name, validate_phone_number, validate_pincode
from .models import Order


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['name', 'phone', 'email', 'address', 'city', 'pincode', 'payment_method']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'Receiver Name',
                'minlength': '2',
                'maxlength': '120',
                'pattern': r"[A-Za-z][A-Za-z\s.'-]{1,119}",
                'title': 'Enter receiver name using letters only',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'type': 'tel',
                'inputmode': 'tel',
                'maxlength': '15',
                'placeholder': '10-digit mobile number',
                'pattern': r'(?:\+91[\-\s]?)?[6-9]\d{4}[\-\s]?\d{5}',
                'title': 'Enter a valid 10-digit Indian mobile number starting with 6-9',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'order.updates@example.com',
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'rows': 3,
                'minlength': '5',
                'placeholder': 'Flat/House No., Street, Landmark',
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'City / Town',
                'minlength': '2',
                'maxlength': '100',
                'pattern': r"[A-Za-z][A-Za-z\s.'-]{1,99}",
                'title': 'Enter a valid city name using letters only',
            }),
            'pincode': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'inputmode': 'numeric',
                'minlength': '6',
                'maxlength': '6',
                'pattern': r'[1-9][0-9]{5}',
                'placeholder': 'e.g. 110001',
                'title': 'Enter a valid 6-digit pincode',
            }),
            'payment_method': forms.Select(attrs={
                'class': 'form-select bg-dark text-light border-secondary',
            }),
        }

    def clean_name(self):
        return validate_person_name(self.cleaned_data.get('name'), "Full Name")

    def clean_phone(self):
        return validate_phone_number(self.cleaned_data.get('phone'))

    def clean_city(self):
        return validate_person_name(self.cleaned_data.get('city'), "City")

    def clean_pincode(self):
        return validate_pincode(self.cleaned_data.get('pincode'))
