from collections import ChainMap
from itertools import count


class User:
    def __init__(self, name, user_id, role):
        self.name = name
        self.user_id = user_id
        self.role = role

    def __repr__(self):
        return (
            f"{type(self).__name__}(name={self.name!r}, "
            f"user_id={self.user_id!r}, role={self.role!r})"
        )


class CRMComponent:
    """A stand-in CRM component that hands out sequential user IDs."""

    def __init__(self, name, first_id=1):
        self.name = name
        self.user_id = count(first_id)


class CRMUser(User):
    def __init__(self, name, component, **kwargs):
        defaults = {"user_id": next(component.user_id), "role": "read"}
        super().__init__(name, **ChainMap(kwargs, defaults))


if __name__ == "__main__":
    sales = CRMComponent("sales", first_id=100)
    print(CRMUser("Jane", sales))
    print(CRMUser("John", sales, role="admin"))
    print(CRMUser("Mike", sales, user_id=1, role="write"))
