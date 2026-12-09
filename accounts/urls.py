"""Defines URL patterns for user accounts."""

from django.urls import include, path

from . import views

app_name = 'accounts'

urlpatterns = [
    # Django's built-in login and logout URLs.
    path('', include('django.contrib.auth.urls')),

    # User registration page.
    path('register/', views.register, name='register'),
]