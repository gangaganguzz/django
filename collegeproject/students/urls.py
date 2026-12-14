from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.student_list, {
        'message': 'Welcome to Students Page'
    }, name='student_list'),
]