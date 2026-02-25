class Person:
    """Base class for shared attributes."""

    def __init__(self, name: str, email: str):
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    def __repr__(self):
        return f"{self.name} ({self.email})"