from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_api, name='signup'),
    path('login/', views.login_api, name='login'),
    path('add-note/', views.add_note_api, name='add_note'),
    path('notes/', views.list_notes_api, name='list_notes'),
]