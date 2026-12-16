
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin Page
    path('admin/', admin.site.urls),

    # Counter App URLs
    path('', include('counter.urls')),
]
