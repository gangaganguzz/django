
from django.shortcuts import render

def employee_list(request):

    employees = [
        {
            'name': 'Arun',
            'job_title': 'Python Developer',
            'salary': 30000,
            'is_full_time': True
        },
        {
            'name': 'Anu',
            'job_title': 'Web Designer',
            'salary': 25000,
            'is_full_time': False
        },
        {
            'name': 'Rahul',
            'job_title': 'Tester',
            'salary': 28000,
            'is_full_time': True
        }
    ]

    return render(request, 'employee/employee_list.html', {'employees': employees})
