"""
URL configuration for event_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from events.views import cancel_registration
from django.contrib import admin
from django.urls import path
from events.views import home,register,success, event_detail,registration_detail,my_registrations,cancel_registration

urlpatterns = [
    path('',home, name='home'),
    path('register/<int:event_id>/',register,name='register'),
    path('success/<int:registration_id>/',success,name="success"),
    path("event/<int:event_id>/",event_detail,name="event_detail"),
    path("registration/<int:registration_id>/",registration_detail,name="registration_detail"),
    path("cancel/<int:registration_id>/",cancel_registration,name="cancel_registration"),
    path("my-registrations/",my_registrations,name="my_registrations"),
    path('admin/', admin.site.urls),
]
