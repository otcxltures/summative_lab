import json
import os
from typing import List


class Storage:
    """Simple JSON-backed storage for users, projects, and tasks."""

    def __init__(self, path: str = 'data/data.json'):
        self.path = path
        self.data = {"users": [], "projects": [], "tasks": []}

    def load(self):
        try:
            with open(self.path, 'r') as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = {"users": [], "projects": [], "tasks": []}
        except json.JSONDecodeError:
            # corrupted file — reset
            self.data = {"users": [], "projects": [], "tasks": []}

    def save(self):
        os.makedirs(os.path.dirname(self.path) or '.', exist_ok=True)
        with open(self.path, 'w') as f:
            json.dump(self.data, f, indent=2)

    def _next_id(self, collection: str) -> int:
        items = self.data.get(collection, [])
        if not items:
            return 1
        return max(i.get('id', 0) for i in items) + 1

    # Users
    def add_user(self, user: dict) -> dict:
        user = dict(user)
        user['id'] = self._next_id('users')
        user.setdefault('projects', [])
        self.data['users'].append(user)
        return user

    def get_users(self) -> List[dict]:
        return list(self.data.get('users', []))

    def find_user_by_name(self, name: str):
        for u in self.data.get('users', []):
            if u.get('name') == name:
                return u
        return None

    def update_user(self, user: dict):
        for i, u in enumerate(self.data.get('users', [])):
            if u.get('id') == user.get('id'):
                self.data['users'][i] = user
                return True
        return False

    # Projects
    def add_project(self, project: dict) -> dict:
        project = dict(project)
        project['id'] = self._next_id('projects')
        project.setdefault('tasks', [])
        self.data['projects'].append(project)
        # attach to owner
        owner_id = project.get('owner_id')
        if owner_id:
            for u in self.data.get('users', []):
                if u.get('id') == owner_id:
                    u.setdefault('projects', []).append(project['id'])
                    break
        return project

    def get_projects(self) -> List[dict]:
        return list(self.data.get('projects', []))

    def find_project_by_title(self, title: str):
        for p in self.data.get('projects', []):
            if p.get('title') == title:
                return p
        return None

    def update_project(self, project: dict):
        for i, p in enumerate(self.data.get('projects', [])):
            if p.get('id') == project.get('id'):
                self.data['projects'][i] = project
                return True
        return False

    # Tasks
    def add_task(self, task: dict) -> dict:
        task = dict(task)
        task['id'] = self._next_id('tasks')
        self.data['tasks'].append(task)
        # attach to project
        project_id = task.get('project_id')
        if project_id:
            for p in self.data.get('projects', []):
                if p.get('id') == project_id:
                    p.setdefault('tasks', []).append(task['id'])
                    break
        return task

    def get_tasks(self) -> List[dict]:
        return list(self.data.get('tasks', []))

    def find_task_by_id(self, id: int):
        for t in self.data.get('tasks', []):
            if t.get('id') == id:
                return t
        return None

    def update_task(self, task: dict):
        for i, t in enumerate(self.data.get('tasks', [])):
            if t.get('id') == task.get('id'):
                self.data['tasks'][i] = task
                return True
        return False
