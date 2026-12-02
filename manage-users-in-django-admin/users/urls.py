from django.urls import path

from users import views

urlpatterns = [
    path("users/", views.users_list_view, name="users-list"),
    path(
        "users/decorated/",
        views.users_list_view_decorated,
        name="users-list-decorated",
    ),
]
