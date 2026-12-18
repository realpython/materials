from django.contrib.auth.decorators import permission_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.shortcuts import render


def users_list_view(request):
    if not request.user.has_perm("auth.view_user"):
        raise PermissionDenied()
    return render(
        request, "users/user_list.html", {"users": User.objects.all()}
    )


@permission_required("auth.view_user")
def users_list_view_decorated(request):
    return render(
        request, "users/user_list.html", {"users": User.objects.all()}
    )
