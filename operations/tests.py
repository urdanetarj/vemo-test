from django.core import mail
from django.test import override_settings
from rest_framework import status
from rest_framework.test import APITestCase

from operations.models import Operation


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class OperationApiTests(APITestCase):
    def test_create_operation_calculates_carbon_score(self):
        payload = {
            "operation_id": "op_123",
            "type": "transfer",
            "amount": 125.5,
            "user_email": "test@example.com",
        }

        response = self.client.post("/api/operations/", payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Operation.objects.count(), 1)
        self.assertEqual(Operation.objects.get().operation_id, "op_123")
        self.assertEqual(Operation.objects.get().carbon_score, 8.79)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["test@example.com"])
        self.assertIn("op_123", mail.outbox[0].subject)

    def test_create_operation_ignores_client_carbon_score(self):
        payload = {
            "operation_id": "op_456",
            "type": "payment",
            "amount": 200,
            "carbon_score": 999,
            "user_email": "test@example.com",
        }

        response = self.client.post("/api/operations/", payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.json()["carbon_score"], 10.0)

    def test_list_operations(self):
        Operation.objects.create(
            operation_id="op_789",
            type="withdrawal",
            amount=80,
            carbon_score=7.2,
            user_email="test@example.com",
        )
        Operation.objects.create(
            operation_id="op_790",
            type="payment",
            amount=20,
            carbon_score=1.0,
            user_email="other@example.com",
        )

        response = self.client.get("/api/operations/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 2)
        self.assertEqual(response.json()[0]["operation_id"], "op_790")
        self.assertEqual(response.json()[1]["operation_id"], "op_789")
