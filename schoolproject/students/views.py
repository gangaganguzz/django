from django.shortcuts import render


def home(request):

    students = ['Anu', 'Rahul', 'Meera', 'Arun']

    return render(request, 'home.html', {'students': students})


def result(request, name):

    results = {
        'Anu': 85,
        'Rahul': 90,
        'Meera': 95,
        'Arun': 78
    }

    marks = results.get(name)

    return render(request, 'result.html', {
        'name': name,
        'marks': marks
    })