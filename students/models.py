from django.db import models


class Student(models.Model):
    name = models.CharField("Аты-жөні", max_length=100)
    group = models.CharField("Тобы", max_length=50)
    age = models.IntegerField("Жасы")

    def __str__(self):
        return self.name


class Teacher(models.Model):
    full_name = models.CharField("Аты-жөні", max_length=100)
    subject = models.CharField("Пәні", max_length=100)
    experience = models.PositiveIntegerField("Еңбек өтілі (жыл)")

    def __str__(self):
        return self.full_name
