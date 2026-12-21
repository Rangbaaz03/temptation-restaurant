from django import forms
from core.validators import validate_person_name, validate_phone_number
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'Your Name',
                'minlength': '2',
                'maxlength': '120',
                'pattern': r"[A-Za-z][A-Za-z\s.'-]{1,119}",
                'title': 'Enter your name using letters only',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'Your Email Address',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'type': 'tel',
                'inputmode': 'tel',
                'maxlength': '15',
                'placeholder': 'Phone Number (Optional)',
                'pattern': r'(?:(?:\+91[\-\s]?)?[6-9]\d{4}[\-\s]?\d{5}|0\d{2,4}[\-\s]?\d{6,8})',
                'title': 'Enter a valid 10-digit mobile or landline number',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'placeholder': 'Subject of your message',
                'minlength': '3',
                'maxlength': '200',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-light border-secondary',
                'rows': 4,
                'minlength': '5',
                'placeholder': 'How can we help you?',
            }),
        }

    def clean_name(self):
        return validate_person_name(self.cleaned_data.get('name'), "Name")

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone or not phone.strip():
            return ""
        return validate_phone_number(phone, allow_landline=True)
