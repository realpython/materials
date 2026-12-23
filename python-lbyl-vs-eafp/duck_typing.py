from collections import deque


def add_user_lbyl(username, users):
    if isinstance(users, list):
        users.append(username)


def add_user_eafp(username, users):
    try:
        users.append(username)
    except AttributeError:
        pass


def get_user_roles_lbyl(user):
    if hasattr(user, "roles"):
        return user.roles
    return None


def get_user_roles_eafp(user):
    try:
        return user.roles
    except AttributeError:
        return None


class User:
    def __init__(self, roles):
        self.roles = roles


if __name__ == "__main__":
    for add_user in (add_user_lbyl, add_user_eafp):
        print(add_user.__name__)
        for users in (["john"], deque(["john"])):
            add_user("jane", users)
            print(users)

    for get_user_roles in (get_user_roles_lbyl, get_user_roles_eafp):
        print(get_user_roles.__name__)
        print(get_user_roles(User(["admin", "editor"])))
        print(get_user_roles(object()))
