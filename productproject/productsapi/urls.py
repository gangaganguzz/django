from django.urls import path
from . import views

urlpatterns = [
    # Existing API URLs
    path('', views.home, name='home'),

    path('simpleapi', views.simpleapi, name='simple_api'),
    path('signup', views.signup, name='signup_api'),
    path('login', views.login, name='login_api'),

    # Normal CRUD URLs
    path('create/', views.product_create, name='createproduct'),
    path('retrieve/', views.product_read, name='retrieveproduct'),
    path('update/<int:id>/', views.product_update, name='updateproduct'),
    path('delete/<int:id>/', views.product_delete, name='deleteproduct'),
    path('api/products/create/', views.product_create_api, name='product_create_api'),
    path('api/products/', views.product_read_api, name='product_read_api'),
    path('api/products/<int:id>/', views.product_update_api, name='product_update_api'),
    path('api/products/delete/<int:id>/', views.product_delete_api, name='product_delete_api'),
]