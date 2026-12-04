from django.urls import path
from .views import (
    HomeView,
    StudentView, DetailStudentView, CreateStudentView,
    TeacherView, DetailTeacherView, CreateTeacherView,
    SubjectView, DetailSubjectView, CreateSubjectView
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('students/', StudentView.as_view(), name='students'),
    path('students/<int:pk>/', DetailStudentView.as_view(), name='detail_student'),
    path('student/create/', CreateStudentView.as_view(), name='create_student'),
    path('teachers/', TeacherView.as_view(), name='teachers'),
    path('teachers/<int:pk>/', DetailTeacherView.as_view(), name='detail_teacher'),
    path('teachers/create/', CreateTeacherView.as_view(), name='create_teacher'),
    path('subjects/', SubjectView.as_view(), name='subjects'),
    path('subjects/<int:pk>/', DetailSubjectView.as_view(), name='detail_subject'),
    path('subjects/create/', CreateSubjectView.as_view(), name='create_subject'),
]