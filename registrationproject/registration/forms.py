from django import forms

class RegistrationForm(forms.Form):

    full_name = forms.CharField(
        min_length=5,
        max_length=50,
        error_messages={
            'min_length': 'Full name must contain at least 5 characters.',
            'max_length': 'Full name cannot exceed 50 characters.'
        }
    )

    email = forms.EmailField()

    password = forms.CharField(
        min_length=8,
        max_length=20,
        widget=forms.PasswordInput(),
        error_messages={
            'min_length': 'Password must contain at least 8 characters.',
            'max_length': 'Password cannot exceed 20 characters.'
        }
    )