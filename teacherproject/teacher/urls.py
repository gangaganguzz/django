from django.urls import path
from . import views

urlpatterns = [
    path('', views.teacher_register, name='teacher_register'),
]