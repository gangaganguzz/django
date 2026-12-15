from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# View all students and search students
def student_list(request):
    query = request.GET.get('search')

    students = Student.objects.all()

    if query:
        students = students.filter(name__icontains=query)

    return render(request, 'student/student_list.html', {
        'students': students
    })

# Add student
def add_student(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'student/student_form.html', {
        'form': form,
        'title': 'Add Student'
    })

# Edit student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'student/student_form.html', {
        'form': form,
        'title': 'Edit Student'
    })

# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'student/student_confirm_delete.html', {
        'student': student
    })