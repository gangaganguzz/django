from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['full_name', 'course', 'phone_number', 'email', 'id_card']

    def clean_id_card(self):
        file = self.cleaned_data.get('id_card')

        if file:
            allowed_extensions = ['.jpg', '.jpeg', '.png']
            extension = file.name.lower().rsplit('.', 1)[-1]

            if '.' not in file.name or '.' + extension not in allowed_extensions:
                raise forms.ValidationError(
                    'Only JPG, JPEG and PNG files are allowed.'
                )

        return file