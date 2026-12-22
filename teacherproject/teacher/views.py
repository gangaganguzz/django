from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import TeacherForm


def teacher_register(request):

    if request.method == 'POST':
        form = TeacherForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher registered successfully!')
            return redirect('teacher_register')

    else:
        form = TeacherForm()

    return render(request, 'teacher/teacher_form.html', {
        'form': form
    })