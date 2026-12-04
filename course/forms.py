from django import forms
from .models import Student, Teacher, Subject
class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ("first_name", "last_name", "email", "jins", "sertifikat")
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ("first_name", "last_name", "age")
class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ("subject", "student", "teacher", "ball")