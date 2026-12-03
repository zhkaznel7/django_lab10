from django.urls import path

from . import views

urlpatterns = [
    path("", views.student_list, name="student_list"),
    path("add/", views.student_add, name="student_add"),
    path("edit/<int:pk>/", views.student_edit, name="student_edit"),
    path("delete/<int:pk>/", views.student_delete, name="student_delete"),
    path("teachers/", views.teacher_list, name="teacher_list"),
    path("teachers/add/", views.teacher_add, name="teacher_add"),
    path("teachers/edit/<int:pk>/", views.teacher_edit, name="teacher_edit"),
    path("teachers/delete/<int:pk>/", views.teacher_delete, name="teacher_delete"),
]
