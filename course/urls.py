from django.urls import path
from .views import (
    HomeView,
    StudentView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('students/', StudentView.as_view(), name='students'),
]