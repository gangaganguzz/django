from django.urls import path
from . import views

urlpatterns = [
    # Home Page
    path('', views.signup_view, name='home'),

    # Signup Page
    path('signup/', views.signup_view, name='signup'),

    # Login Page
    path('login/', views.login_view, name='login'),

    # Visit Counter Page
    path('visit-counter/', views.visit_counter_view, name='visit_counter'),

    # Logout
    path('logout/', views.logout_view, name='logout'),
]