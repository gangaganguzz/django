from django.shortcuts import render
from .forms import EventRegistrationForm
from .models import EventRegistration

def register_event(request):
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)

        if form.is_valid():
            registration = EventRegistration()
            registration.full_name = form.cleaned_data['full_name']
            registration.email = form.cleaned_data['email']
            registration.phone = form.cleaned_data['phone']
            registration.event_name = form.cleaned_data['event_name']

            registration.save()

            return render(request, 'success.html', {
                'name': registration.full_name
            })

    else:
        form = EventRegistrationForm()

    return render(request, 'index.html', {'form': form})