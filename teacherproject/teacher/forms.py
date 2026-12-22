from django import forms
from .models import Teacher


class TeacherForm(forms.ModelForm):

    class Meta:
        model = Teacher
        fields = '__all__'

    def clean_profile_photo(self):
        photo = self.cleaned_data.get('profile_photo')

        if photo:
            allowed_extensions = ['jpg', 'jpeg', 'png']
            extension = photo.name.rsplit('.', 1)[-1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    'Only JPG, JPEG and PNG files are allowed.'
                )

            try:
                from PIL import Image
                image = Image.open(photo)
                image.verify()

                if image.format not in ['JPEG', 'PNG']:
                    raise forms.ValidationError(
                        'Please upload a valid JPG, JPEG or PNG image.'
                    )

            except Exception:
                raise forms.ValidationError(
                    'Please upload a valid image file.'
                )

        return photo