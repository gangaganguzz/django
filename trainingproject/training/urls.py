from django.urls import path
from . import views

urlpatterns = [
    path('', views.certificate_form, name='certificate_form'),
]