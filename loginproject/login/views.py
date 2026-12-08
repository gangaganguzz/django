
from django.shortcuts import render

def login_page(request):

    email_error = ""
    password_error = ""
    success_message = ""

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        if not email or '@' not in email or '.' not in email.split('@')[-1]:
            email_error = "Enter a valid email address."

        elif email.lower().endswith('@gmail.com'):
            email_error = "Gmail addresses are not allowed."

        if not password or len(password) < 6:
            password_error = "Password must be at least 6 characters long."

        if not email_error and not password_error:
            success_message = f"Thank you! Login successful for {email}."

    else:
        email = ""
        password = ""

    return render(request, 'login/login.html', {
        'email': email,
        'email_error': email_error,
        'password_error': password_error,
        'success_message': success_message
    })