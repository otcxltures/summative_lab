class Task:
    """Task model representing work items within projects."""

    def __init__(self, title: str, status: str = "todo", assigned_to: int = None, project_id: int = None, id: int = None):
        self.id = id
        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.project_id = project_id

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "project_id": self.project_id,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d.get("title"), d.get("status", "todo"), assigned_to=d.get("assigned_to"), project_id=d.get("project_id"), id=d.get("id"))

    def __repr__(self):
        return f"Task(id={self.id}, title={self.title}, status={self.status})"
