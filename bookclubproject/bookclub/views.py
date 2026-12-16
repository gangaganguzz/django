from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required


# Signup View
def signup_view(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'bookclub/signup.html', {'form': form})


# Login View
def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect('welcome')

    else:
        form = AuthenticationForm()

    return render(request, 'bookclub/login.html', {'form': form})


# Welcome View
@login_required(login_url='login')
def welcome_view(request):

    visit_count = request.session.get('visit_count', 0)

    visit_count += 1

    request.session['visit_count'] = visit_count

    return render(request, 'bookclub/welcome.html', {
        'visit_count': visit_count
    })


# Logout View
def logout_view(request):

    logout(request)

    return redirect('login')