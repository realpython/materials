from django.contrib import admin
from django.contrib.auth.models import Permission, User
from django.test import RequestFactory, TestCase

from users.admin import CustomUserAdmin, NoDeleteUserAdmin


class CustomUserAdminTests(TestCase):
    def setUp(self):
        self.model_admin = CustomUserAdmin(User, admin.site)
        self.superuser = User.objects.create_superuser(
            username="superhaki", password="secret"
        )
        self.staff = User.objects.create_user(
            username="staff", password="secret", is_staff=True
        )
        self.staff.user_permissions.add(
            Permission.objects.get(codename="view_user")
        )
        self.other = User.objects.create_user(username="other")

    def request_for(self, user):
        request = RequestFactory().get("/admin/auth/user/")
        request.user = user
        return request

    def disabled_fields(self, user, obj):
        form = self.model_admin.get_form(self.request_for(user), obj)
        # Django always disables the read-only password hash field
        return {
            name
            for name, field in form.base_fields.items()
            if field.disabled and name != "password"
        }

    def test_date_joined_is_read_only(self):
        self.assertIn("date_joined", self.model_admin.readonly_fields)

    def test_superuser_can_edit_everything(self):
        self.assertEqual(
            self.disabled_fields(self.superuser, self.other), set()
        )

    def test_staff_cannot_grant_superuser_or_permissions(self):
        self.assertEqual(
            self.disabled_fields(self.staff, self.other),
            {"username", "is_superuser", "user_permissions"},
        )

    def test_staff_cannot_edit_own_permissions(self):
        self.assertEqual(
            self.disabled_fields(self.staff, self.staff),
            {
                "username",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            },
        )

    def test_add_form_has_no_permission_fields(self):
        # The first step of the two-step add form only has the username and
        # password fields, so the membership check avoids a KeyError.
        self.assertEqual(self.disabled_fields(self.staff, None), {"username"})

    def test_activate_users_hidden_without_change_permission(self):
        actions = self.model_admin.get_actions(self.request_for(self.staff))
        self.assertNotIn("activate_users", actions)

    def test_activate_users_available_with_change_permission(self):
        actions = self.model_admin.get_actions(
            self.request_for(self.superuser)
        )
        self.assertIn("activate_users", actions)

    def test_no_delete_user_admin(self):
        model_admin = NoDeleteUserAdmin(User, admin.site)
        request = self.request_for(self.superuser)
        self.assertFalse(model_admin.has_delete_permission(request))


class UsersListViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="haki", password="secret"
        )

    def test_views_require_view_permission(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get("/users/").status_code, 403)
        response = self.client.get("/users/decorated/")
        self.assertEqual(response.status_code, 302)

    def test_views_with_view_permission(self):
        self.user.user_permissions.add(
            Permission.objects.get(codename="view_user")
        )
        self.client.force_login(self.user)
        response = self.client.get("/users/")
        self.assertContains(response, "haki")
        self.assertNotContains(response, "Delete user!")
        response = self.client.get("/users/decorated/")
        self.assertEqual(response.status_code, 200)

    def test_delete_button_with_delete_permission(self):
        self.user.user_permissions.add(
            *Permission.objects.filter(
                codename__in=["view_user", "delete_user"]
            )
        )
        self.client.force_login(self.user)
        self.assertContains(self.client.get("/users/"), "Delete user!")
