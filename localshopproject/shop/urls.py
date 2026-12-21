from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_product, name='add_product'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('download-pdf/<int:pk>/', views.download_pdf, name='download_pdf'),
    path('send-email/<int:pk>/', views.send_product_email, name='send_email'),
]