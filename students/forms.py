from django.forms import ModelForm

from .models import Student, Teacher


class StudentForm(ModelForm):
    class Meta:
        model = Student
        fields = ("name", "group", "age")


class TeacherForm(ModelForm):
    class Meta:
        model = Teacher
        fields = ("full_name", "subject", "experience")
