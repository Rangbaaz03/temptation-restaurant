import re
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from core.validators import validate_person_name


class UserRegistrationForm(forms.ModelForm):
    full_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg bg-dark text-light border-secondary',
            'placeholder': 'Enter your full name',
            'autocomplete': 'name',
            'minlength': '2',
            'maxlength': '150',
            'pattern': r"[A-Za-z][A-Za-z\s.'-]{1,149}",
            'title': 'Enter your full name using letters only',
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg bg-dark text-light border-secondary',
            'placeholder': 'name@example.com',
            'autocomplete': 'email',
        })
    )
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg bg-dark text-light border-secondary',
            'placeholder': 'Choose a username',
            'autocomplete': 'username',
            'minlength': '3',
            'maxlength': '150',
            'pattern': r'(?=.*[A-Za-z])[A-Za-z0-9_.-]{3,150}',
            'title': 'At least 3 characters (letters, numbers, _, ., -; cannot be numbers only)',
        })
    )
    password = forms.CharField(
        min_length=6,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg bg-dark text-light border-secondary',
            'placeholder': 'Create a strong password (min 6 chars)',
            'autocomplete': 'new-password',
            'minlength': '6',
        })
    )
    confirm_password = forms.CharField(
        min_length=6,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg bg-dark text-light border-secondary',
            'placeholder': 'Confirm your password',
            'autocomplete': 'new-password',
            'minlength': '6',
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean_full_name(self):
        return validate_person_name(self.cleaned_data.get('full_name'), "Full Name")

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.")
        return email

    def clean_username(self):
        username = (self.cleaned_data.get('username') or '').strip()
        if len(username) < 3:
            raise ValidationError("Username must be at least 3 characters long.")
        if username.isdigit():
            raise ValidationError("Username cannot contain only numbers.")
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", username):
            raise ValidationError("Username may only contain letters, numbers, underscores, dots, and hyphens.")
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("This username is already taken. Please choose another.")
        return username

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            validate_password(password)
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        full_name = self.cleaned_data.get('full_name', '')
        parts = full_name.split(' ', 1)
        user.first_name = parts[0]
        user.last_name = parts[1] if len(parts) > 1 else ''
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user
