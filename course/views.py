from django.shortcuts import render
from django.views import View
from .models import Student,Subject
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

class SubjecktView(View):
    def get(self, request):
        subjeckt = Subject.objects.all()
        print(type(subjeckt))
        print(subjeckt)
        return render(
            request,
            'subjeckt/subjeckt.html',
            {
                'subjeckt': subjeckt,
            }
        )

class DetailSubjectView(View):
    def get(self, request, pk):
        subject = Subject.objects.get(pk=pk)
        return render(
            request,
            'subject/detail_subject.html',
            {
                'subject': subject,
            }
        )