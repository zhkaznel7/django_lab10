from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher


@require_http_methods(["GET", "HEAD"])
def student_list(request):
    records = Student.objects.order_by("name", "pk")
    return render(request, "students/student_list.html", {"records": records})


@require_http_methods(["GET", "POST"])
def student_add(request):
    form = StudentForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form})


@require_http_methods(["GET", "POST"])
def student_edit(request, pk):
    record = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST if request.method == "POST" else None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "editing": True})


@require_http_methods(["GET", "POST"])
def student_delete(request, pk):
    record = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"record": record})


@require_http_methods(["GET", "HEAD"])
def teacher_list(request):
    records = Teacher.objects.order_by("full_name", "pk")
    return render(request, "students/teacher_list.html", {"records": records})


@require_http_methods(["GET", "POST"])
def teacher_add(request):
    form = TeacherForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "students/teacher_form.html", {"form": form})


@require_http_methods(["GET", "POST"])
def teacher_edit(request, pk):
    record = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST if request.method == "POST" else None, instance=record)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "students/teacher_form.html", {"form": form, "editing": True})


@require_http_methods(["GET", "POST"])
def teacher_delete(request, pk):
    record = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect("teacher_list")
    return render(request, "students/teacher_confirm_delete.html", {"record": record})
