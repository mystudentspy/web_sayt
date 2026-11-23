from django.shortcuts import render
from django.views import View
from .models import Student
class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html'
        )
class StudentView(View):
    def get(self, request):
        students = Student.objects.all()
        print(type(students))
        print(students)
        return render(
            request,
            'student/student.html',
            {
                'students': students,
            }
        )