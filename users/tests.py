from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase


User = get_user_model()


class PublicLoginTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="demo",
            email="demo@example.com",
            password="demo1234",
        )

    def test_public_login_returns_jwt_tokens(self):
        response = self.client.post(
            "/public/auth/login/",
            {
                "email": "demo@example.com",
                "password": "demo1234",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.json())
        self.assertIn("refresh", response.json())
        self.assertEqual(response.json()["user"]["email"], "demo@example.com")

    def test_public_login_rejects_invalid_credentials(self):
        response = self.client.post(
            "/public/auth/login/",
            {
                "email": "demo@example.com",
                "password": "wrong-password",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
