from .person import Person


class User(Person):
    """User model representing an account in the tracker."""

    def __init__(self, name: str, email: str, id: int = None):
        super().__init__(name, email)
        self.id = id
        self.projects = []

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email, "projects": self.projects}

    @classmethod
    def from_dict(cls, d):
        u = cls(d.get("name"), d.get("email"), id=d.get("id"))
        u.projects = d.get("projects", [])
        return u

    def __repr__(self):
        return f"User(id={self.id}, name={self.name}, email={self.email})"
