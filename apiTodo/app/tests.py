from django.contrib.auth.hashers import check_password
from rest_framework.test import APITestCase

from app.models.userModel import User


class UserApiTests(APITestCase):
    def test_create_user_hashes_password_and_hides_it(self):
        response = self.client.post(
            "/user/",
            {"name": "Maria", "email": "maria@example.com", "password": "senha123"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("password", response.data)

        user = User.objects.get(email="maria@example.com")
        self.assertNotEqual(user.password, "senha123")
        self.assertTrue(check_password("senha123", user.password))

    def test_update_user_password_rehashes(self):
        user = User.objects.create(
            name="Maria",
            email="maria@example.com",
            password="senha-antiga",
        )
        response = self.client.patch(
            f"/user/{user.id}/",
            {"password": "senha-nova"},
            format="json",
        )
        self.assertEqual(response.status_code, 200)

        user.refresh_from_db()
        self.assertTrue(check_password("senha-nova", user.password))
        self.assertFalse(check_password("senha-antiga", user.password))


class TodoApiTests(APITestCase):
    def setUp(self):
        response = self.client.post(
            "/user/",
            {"name": "Maria", "email": "maria@example.com", "password": "senha123"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.user_id = response.data["id"]

    def test_create_and_list_todo(self):
        created = self.client.post(
            "/todo/",
            {"name": "Estudar Django", "userId": self.user_id},
            format="json",
        )
        self.assertEqual(created.status_code, 201)
        self.assertFalse(created.data["done"])
        self.assertEqual(created.data["userInfo"]["email"], "maria@example.com")

        listed = self.client.get("/todo/")
        self.assertEqual(listed.status_code, 200)
        self.assertEqual(len(listed.data), 1)
        self.assertEqual(listed.data[0]["name"], "Estudar Django")
