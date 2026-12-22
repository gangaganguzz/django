from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StudentForm

def register(request):

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully!')
            return redirect('register')

    else:
        form = StudentForm()

    return render(request, 'student/register.html', {'form': form})