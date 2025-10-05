from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class LoginTestCase(APITestCase):
    def setUp(self):
        self.admin_user = get_user_model().objects.create_superuser(
            username="admin", email="admin@example.com", password="adminpass"
        )

        self.normal_user = get_user_model().objects.create_user(
            username="testuser", email="testuser@example.com", password="testpass"
        )

        self.url_login = reverse("accounts:login")
        self.url_logout = reverse("accounts:logout")
        self.url_token_verify = reverse("accounts:token_verify")
        self.url_token_refresh = reverse("accounts:token_refresh")

    def test_login_admin_user(self):
        login = self.client.login(username="admin", password="adminpass")
        self.assertTrue(login)

    def test_login_normal_user(self):
        login = self.client.login(username="testuser", password="testpass")
        self.assertTrue(login)

    def test_logout_normal_user(self):
        response_login = self.client.post(
            self.url_login,
            data={"username": "testuser", "password": "testpass"},
            format="json",
        )

        access = response_login.data["access"]
        refresh = response_login.data["refresh"]

        verify_token = self.client.post(self.url_token_verify, data={"token": access})
        self.assertEqual(verify_token.status_code, status.HTTP_200_OK)
        self.assertEqual(verify_token.data, {})

        self.client.post(self.url_logout, data={"refresh": refresh})
        self.assertTrue(verify_token.status_code, 200)

        refresh_again = self.client.post(
            self.url_token_refresh, data={"refresh": refresh}
        )
        self.assertTrue(refresh_again.status_code, 400)
