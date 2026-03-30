import json

from django.test import Client, TestCase
from django.urls import reverse

from .models import Task


class CoreUrlsTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_returns_ok_payload(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_healthcheck_returns_healthy(self):
        response = self.client.get(reverse("healthcheck"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"healthy": True})

    def test_create_task(self):
        response = self.client.post(
            reverse("tasks-collection"),
            data=json.dumps(
                {
                    "title": "Preparar live coding",
                    "description": "Resolver CRUD con Django",
                    "is_completed": False,
                }
            ),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 1)
        self.assertEqual(Task.objects.get().title, "Preparar live coding")

    def test_list_tasks(self):
        Task.objects.create(title="Tarea 1")
        Task.objects.create(title="Tarea 2", is_completed=True)

        response = self.client.get(reverse("tasks-collection"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()["results"]), 2)

    def test_update_task(self):
        task = Task.objects.create(title="Pendiente")

        response = self.client.put(
            reverse("task-detail", args=[task.id]),
            data=json.dumps(
                {
                    "title": "Resuelta",
                    "description": "Actualizada",
                    "is_completed": True,
                }
            ),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        task.refresh_from_db()
        self.assertTrue(task.is_completed)
        self.assertEqual(task.title, "Resuelta")

    def test_delete_task(self):
        task = Task.objects.create(title="Eliminar")

        response = self.client.delete(reverse("task-detail", args=[task.id]))

        self.assertEqual(response.status_code, 204)
        self.assertFalse(Task.objects.filter(id=task.id).exists())
