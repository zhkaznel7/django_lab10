from django.test import Client, TestCase
from django.urls import reverse

from .models import Student, Teacher


class StudentTests(TestCase):
    def setUp(self):
        self.record = Student.objects.create(**{"name":"Аяулым Ермек","group":"ИТ-21","age":19})
        self.values = {"name":"Әлихан Садық","group":"ИТ-21","age":20}
        self.list_url = reverse("student_list")

    def test_list(self):
        self.assertContains(self.client.get(self.list_url), str(self.record))

    def test_create(self):
        url = reverse("student_add")
        self.assertContains(self.client.get(url), "Сақтау")
        self.assertRedirects(self.client.post(url, self.values), self.list_url)
        self.assertTrue(Student.objects.filter(**self.values).exists())

    def test_invalid_create(self):
        response = self.client.post(reverse("student_add"), {**self.values, "age": "xyz"})
        self.assertIn("age", response.context["form"].errors)
        self.assertEqual(Student.objects.count(), 1)

    def test_update(self):
        url = reverse("student_edit", args=[self.record.pk])
        self.assertEqual(self.client.get(url).context["form"].instance, self.record)
        self.assertRedirects(self.client.post(url, self.values), self.list_url)
        self.assertTrue(Student.objects.filter(pk=self.record.pk, **self.values).exists())

    def test_delete_only_on_post(self):
        url = reverse("student_delete", args=[self.record.pk])
        self.assertContains(self.client.get(url), str(self.record))
        self.assertEqual(self.client.delete(url).status_code, 405)
        self.assertTrue(Student.objects.filter(pk=self.record.pk).exists())
        self.assertRedirects(self.client.post(url), self.list_url)
        self.assertFalse(Student.objects.filter(pk=self.record.pk).exists())

    def test_csrf_required_for_delete(self):
        client = Client(enforce_csrf_checks=True)
        url = reverse("student_delete", args=[self.record.pk])
        self.assertEqual(client.post(url).status_code, 403)
        self.assertTrue(Student.objects.filter(pk=self.record.pk).exists())
        self.assertContains(client.get(url), "csrfmiddlewaretoken")
        token = client.cookies["csrftoken"].value
        self.assertRedirects(client.post(url, {"csrfmiddlewaretoken": token}), self.list_url)
        self.assertFalse(Student.objects.filter(pk=self.record.pk).exists())

    def test_missing_record(self):
        for action in ("edit", "delete"):
            with self.subTest(action=action):
                url = reverse(f"student_{action}", args=[self.record.pk + 1])
                self.assertEqual(self.client.get(url).status_code, 404)
                self.assertEqual(self.client.post(url).status_code, 404)


class TeacherTests(TestCase):
    def setUp(self):
        self.record = Teacher.objects.create(**{"full_name":"Назгүл Ермекова","subject":"Бағдарламалау","experience":11})
        self.values = {"full_name":"Талғат Сейітов","subject":"Математика","experience":9}
        self.list_url = reverse("teacher_list")

    def test_list(self):
        self.assertContains(self.client.get(self.list_url), str(self.record))

    def test_create(self):
        url = reverse("teacher_add")
        self.assertContains(self.client.get(url), "Сақтау")
        self.assertRedirects(self.client.post(url, self.values), self.list_url)
        self.assertTrue(Teacher.objects.filter(**self.values).exists())

    def test_invalid_create(self):
        response = self.client.post(reverse("teacher_add"), {**self.values, "experience": "xyz"})
        self.assertIn("experience", response.context["form"].errors)
        self.assertEqual(Teacher.objects.count(), 1)

    def test_update(self):
        url = reverse("teacher_edit", args=[self.record.pk])
        self.assertEqual(self.client.get(url).context["form"].instance, self.record)
        self.assertRedirects(self.client.post(url, self.values), self.list_url)
        self.assertTrue(Teacher.objects.filter(pk=self.record.pk, **self.values).exists())

    def test_delete_only_on_post(self):
        url = reverse("teacher_delete", args=[self.record.pk])
        self.assertContains(self.client.get(url), str(self.record))
        self.assertEqual(self.client.delete(url).status_code, 405)
        self.assertTrue(Teacher.objects.filter(pk=self.record.pk).exists())
        self.assertRedirects(self.client.post(url), self.list_url)
        self.assertFalse(Teacher.objects.filter(pk=self.record.pk).exists())

    def test_csrf_required_for_delete(self):
        client = Client(enforce_csrf_checks=True)
        url = reverse("teacher_delete", args=[self.record.pk])
        self.assertEqual(client.post(url).status_code, 403)
        self.assertTrue(Teacher.objects.filter(pk=self.record.pk).exists())
        self.assertContains(client.get(url), "csrfmiddlewaretoken")
        token = client.cookies["csrftoken"].value
        self.assertRedirects(client.post(url, {"csrfmiddlewaretoken": token}), self.list_url)
        self.assertFalse(Teacher.objects.filter(pk=self.record.pk).exists())

    def test_missing_record(self):
        for action in ("edit", "delete"):
            with self.subTest(action=action):
                url = reverse(f"teacher_{action}", args=[self.record.pk + 1])
                self.assertEqual(self.client.get(url).status_code, 404)
                self.assertEqual(self.client.post(url).status_code, 404)
