class Person:
    """Base person class. Provide shared attributes for people."""

    def __init__(self, name: str, email: str):
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @name.setter
    def name(self, value: str):
        self._name = value

    @email.setter
    def email(self, value: str):
        self._email = value

    def __repr__(self):
        return f"Person(name={self._name}, email={self._email})"
