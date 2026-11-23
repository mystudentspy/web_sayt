from django.contrib import admin
from import_export.admin import ImportExportModelAdmin

from .models import Student, Teacher, Subject

def new_yosh(modeladmin, request, queryset):
    queryset.update(age=50)

def new_ism(modeladmin, request, queryset):
    queryset.update(first_name='akobir')

def seftikat(modeladmin, request, queryset):
    queryset.update(sertifikat=True)

def off(modeladmin, request, queryset):
    queryset.update(sertifikat=False)

@admin.register(Student)
class StudentAdmin(ImportExportModelAdmin):
    list_display = ('first_name', 'last_name', 'age', )
    # list_display_links = ('last_name', 'first_name', 'age')
    # readonly_fields = ('age',)
    # ordering = ('first_name', 'last_name',)
    list_filter = ('last_name', 'first_name', 'age',)
    search_fields = ('first_name', 'last_name',)
    actions = (new_yosh,new_ism)

@admin.register(Teacher)
class TeacherAdmin(ImportExportModelAdmin):
    list_display = ('first_name', 'last_name', 'sertifikat')
    list_filter = ('last_name', 'first_name', 'sertifikat',)
    search_fields = ('first_name', 'last_name','sertifikat')
    actions = (new_yosh,new_ism,seftikat,off)

@admin.register(Subject)
class SubjectAdmin(ImportExportModelAdmin):
    list_display = ('subject', 'teacher', 'student')
    autocomplete_fields = ('student',)
