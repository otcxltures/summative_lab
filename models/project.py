class Project:
    """Project model representing a project owned by a user."""

    def __init__(self, title: str, description: str = "", due_date: str = "", owner_id: int = None, id: int = None):
        self.id = id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner_id = owner_id
        self.tasks = []

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner_id,
            "tasks": self.tasks,
        }

    @classmethod
    def from_dict(cls, d):
        p = cls(d.get("title"), d.get("description", ""), d.get("due_date", ""), owner_id=d.get("owner_id"), id=d.get("id"))
        p.tasks = d.get("tasks", [])
        return p

    def __repr__(self):
        return f"Project(id={self.id}, title={self.title})"
