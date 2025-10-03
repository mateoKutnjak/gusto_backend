import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status

User = get_user_model()

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="alice",
        email="alice@example.com",
        password="S3cur3P@ss!",
        is_active=True,
    )

@pytest.fixture
def urls():
    return {
        "login": reverse("accounts:token_obtain_pair"),
        "refresh": reverse("accounts:token_refresh"),
    }

@pytest.mark.django_db
def test_login_returns_tokens(api_client, user, urls):
    resp = api_client.post(urls["login"], {"username": "alice", "password": "S3cur3P@ss!"}, format="json")
    assert resp.status_code == status.HTTP_200_OK
    assert "access" in resp.data and "refresh" in resp.data

@pytest.mark.django_db
def test_login_wrong_password(api_client, user, urls):
    resp = api_client.post(urls["login"], {"username": "alice", "password": "nope"}, format="json")
    assert resp.status_code == status.HTTP_401_UNAUTHORIZED

@pytest.mark.django_db
def test_token_refresh(api_client, user, urls):
    login = api_client.post(urls["login"], {"username": "alice", "password": "S3cur3P@ss!"}, format="json")
    refresh = login.data["refresh"]
    resp = api_client.post(urls["refresh"], {"refresh": refresh}, format="json")
    assert resp.status_code == status.HTTP_200_OK
    assert "access" in resp.data