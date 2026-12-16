
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Signup Page
def signup_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if not username or not email or not password1 or not password2:
            messages.error(request, 'All fields are required.')

        elif password1 != password2:
            messages.error(request, 'Passwords do not match.')

        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')

        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')

        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )

            messages.success(request, 'Signup successful! Please login.')
            return redirect('login')

    return render(request, 'counter/signup.html')


# Login Page
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('visit_counter')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'counter/login.html')


# Visit Counter Page
@login_required(login_url='login')
def visit_counter_view(request):

    count = request.session.get('visit_count', 0)

    count += 1

    request.session['visit_count'] = count

    return render(
        request,
        'counter/visit_counter.html',
        {'count': count}
    )


# Logout
def logout_view(request):

    if request.method == 'POST':
        logout(request)

        return redirect('login')

    return redirect('visit_counter')
