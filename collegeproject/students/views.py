from django.shortcuts import render


def student_list(request, message):

    students = [
        'Anu',
        'Arun',
        'Meera',
        'Rahul',
    ]

    return render(request, 'students/student_list.html', {
        'students': students,
        'message': message
    })