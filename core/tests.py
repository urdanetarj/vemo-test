from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class CoreApiTests(APITestCase):
    def test_home_returns_ok_payload(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()["status"], "ok")

    def test_healthcheck_returns_healthy(self):
        response = self.client.get(reverse("healthcheck"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), {"healthy": True})

    def test_create_task(self):
        response = self.client.post(
            reverse("tasks-list"),
            data={
                "title": "Preparar live coding",
                "description": "Resolver CRUD con DRF",
                "is_completed": False,
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)
        self.assertEqual(Task.objects.get().title, "Preparar live coding")

    def test_list_tasks(self):
        Task.objects.create(title="Tarea 1")
        Task.objects.create(title="Tarea 2", is_completed=True)

        response = self.client.get(reverse("tasks-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 2)

    def test_update_task(self):
        task = Task.objects.create(title="Pendiente")

        response = self.client.put(
            reverse("tasks-detail", args=[task.id]),
            data={
                "title": "Resuelta",
                "description": "Actualizada",
                "is_completed": True,
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        task.refresh_from_db()
        self.assertTrue(task.is_completed)
        self.assertEqual(task.title, "Resuelta")

    def test_delete_task(self):
        task = Task.objects.create(title="Eliminar")

        response = self.client.delete(reverse("tasks-detail", args=[task.id]))

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Task.objects.filter(id=task.id).exists())

    def test_swagger_ui_is_available(self):
        response = self.client.get(reverse("swagger-ui"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_openapi_schema_is_available(self):
        response = self.client.get(f"{reverse('schema')}?format=json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("openapi", response.json())
